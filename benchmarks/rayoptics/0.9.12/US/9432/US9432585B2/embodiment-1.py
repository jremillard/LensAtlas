"""Zoom lens, 14 elements, 3.985 to 90.859 mm, f/1.65 to 3.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.2  # no value depends on it

POSITIONS = {  # d7, d14, d15, d22, d25
    1: (1.25, 54.692, 14.474, 4.885, 2.181),
    2: (34.006, 21.936, 4.76, 8.547, 8.232),
    3: (52.416, 3.526, 3.974, 8.275, 9.291),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 3.12603e-05, -1.69541e-07, 2.8611e-10, 0.0),
    9: (0.0, 2.16528e-05, 1.07398e-07, 1.17826e-10, -1.13279e-11),
    16: (0.0, -1.94068e-05, -4.84188e-08, -2.12439e-11, 0.0),
    17: (0.0, -1.00916e-05, 1.80254e-08, 2.08346e-10, 0.0),
    20: (0.0, -2.80295e-05, 0.0, 0.0, 0.0),
    23: (0.0, -6.21087e-06, -2.38981e-08, 9.4309e-10, -5.30859e-12),
}  # fmt: skip


def rows(d7, d14, d15, d22, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (177.347, 1.5, 1.90366),  # 1
        (57.87, 9.6, 1.497),
        (2760.0, 0.15, None),
        (64.5, 7.13, 1.59282),
        (750.0, 0.15, None),  # 5
        (66.4, 4.2, 1.8042),
        (154.58, d7, None),
        (300.0, 1.2, 1.88202),
        (11.578, 7.2, None),
        (-20.051, 0.6, 1.881),  # 10
        (-500.0, 0.5, None),
        (55.0, 3.7, 1.92286),
        (-23.851, 0.6, 1.7725),
        (-420.207, d14, None),
        (0.0, d15, None),  # 15
        (15.257, 3.4, 1.68893),
        (54.527, 4.5, None),
        (50.812, 0.7, 1.92119),
        (15.53, 2.1, None),
        (21.004, 3.5, 1.4971),  # 20
        (-24.42, 0.75, 1.71736),
        (-38.001, d22, None),
        (24.387, 4.0, 1.4971),
        (-15.361, 0.6, 1.58144),
        (-36.671, d25, None),  # 25
        (0.0, 2.345, 1.5168),
        (0.0, 1.0, None),
        (0.0, 17.2, 1.5168),
        (0.0, 0.53, None),  # 29
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

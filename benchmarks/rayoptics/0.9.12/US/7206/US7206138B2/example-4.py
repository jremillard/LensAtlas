"""Zoom lens, 7 elements, 5.9 to 17.4 mm, f/2.95 to 5.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d12
    1: (15.13, 5.07),
    2: (6.78, 8.66),
    3: (1.67, 15.13),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00113, -2.41e-05, 4.62e-07),
    4: (0.0, 0.00108, -2.8e-05, 2.45e-07),
    8: (-2.3651, -1.18e-05, -9.11e-06, -2.32e-09),
    13: (0.0, -0.00028, -2.14e-06, 1.88e-07),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (39.1644, 0.8, 1.80642),  # 1
        (8.0692, 0.7, None),
        (13.5781, 1.0, 1.5112),
        (5.7958, 1.74, None),
        (7.416, 2.4, 1.81264),  # 5
        (13.1873, d6, None),
        (0.0, 0.8, None),
        (7.6494, 2.48, 1.52033),
        (-10.897, 0.2, None),
        (4.8124, 1.88, 1.48915),  # 10
        (9.0693, 0.8, 1.85504),
        (3.5314, d12, None),
        (102.0425, 2.16, 1.5112),
        (-10.8957, 1.1, None),
        (0.0, 0.96, 1.54979),  # 15
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51825),
        (0.0, 0.58, None),  # 18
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

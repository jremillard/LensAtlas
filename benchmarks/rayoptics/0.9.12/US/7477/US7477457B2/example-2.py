"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.11 to 4.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.73, 10.87, 2.77, 2.86),
    2: (4.73, 3.73, 8.48, 3.06),
    3: (13.26, 0.66, 10.09, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000191532, -6.16585e-06, 9.93129e-08, -6.19551e-10),
    6: (0.0, 8.5678e-05, 2.37196e-05, -1.32112e-06, 1.29769e-08),
    10: (5.36, -0.000235672, -2.32986e-06, 3.46565e-08, 0.0),
    12: (0.0, -0.000912531, -2.10029e-06, -2.33162e-06, 3.3887e-07),
    13: (0.0, 0.000513813, 9.307e-06, -3.76459e-06, 5.2084e-07),
    17: (0.0, 1.5524e-05, 1.05486e-05, -3.44689e-07, 5.43477e-09),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (23.279, 0.8, 1.92286),  # 1
        (16.155, 0.18, None),
        (17.729, 3.05, 1.85719),
        (577.289, d4, None),
        (-57.796, 0.8, 1.83481),  # 5
        (5.963, 2.79, None),
        (-136.071, 1.78, 1.94595),
        (-16.198, 0.09, None),
        (-14.697, 0.68, 1.83481),
        (-44.81, d10, None),  # 10
        (0.0, 0.1, None),
        (5.548, 2.7, 1.58913),
        (-10.984, 0.1, None),
        (5.51, 1.36, 1.59201),
        (13.333, 0.8, 2.00069),  # 15
        (3.476, d16, None),
        (19.243, 2.07, 1.7433),
        (-28.285, d18, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.36, None),  # 22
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

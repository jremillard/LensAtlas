"""Zoom lens, 6 elements, 28.7 to 56 mm, f/3.62 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (17.5, 10.481, 12.650338),
    2: (10.526, 6.382, 23.87232),
    3: (1.012, 4.5, 34.780763),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    4: (0.0, 0.0, -2.191e-06, 0.0, 8.1146e-09, 0.0, -2.1505e-10, 0.0, 7.6748e-13, 0.0, 0.0),
    5: (0.0, 0.0, -0.00041693, 0.0, -2.2617e-06, 0.0, -1.8938e-08, 0.0, -1.0685e-10, 0.0, 0.0),
    6: (0.0, 0.0, -0.00031075, 0.0, -5.1679e-07, 0.0, 1.9094e-08, 0.0, 1.279e-10, 0.0, 0.0),
    9: (0.0, 5.5964e-05, 3.9386e-05, -2.021e-07, -4.2301e-08, -3.0934e-08, 2.1613e-08, -2.7773e-09, 7.2601e-11, 1.1466e-13, 1.0923e-12),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-618.001, 1.0, 1.6935),  # 1
        (17.058, 1.131, None),
        (17.99, 4.8, 1.807),
        (43.453, d4, None),
        (37.22, 2.819, 1.80518),  # 5
        (20.296, 0.627, None),
        (29.694, 4.375, 1.48749),
        (-10.29, d8, None),
        (-95.67, 3.35, 1.5251),
        (-24.843, 4.576, None),  # 10
        (-9.611, 1.0, 1.48749),
        (1784.089, d12, None),  # 12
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

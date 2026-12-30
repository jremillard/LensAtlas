"""Zoom lens, 16 elements, 7.14 to 49.03 mm, f/2.5 to 3.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d13, d20, d24, d26, d31
    1: (0.9, 20.871, 1.806, 3.002, 0.5, 2.415248),
    2: (24.171, 5.426, 1.837, 1.3, 9.743, 2.42091),
    3: (43.681, 0.6, 3.682, 12.24, 7.994, 2.38789),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 3.4767e-05, 6.3939e-08, -1.5659e-09),
    11: (0.0, -1.1239e-05, -5.0907e-08, -2.0881e-09),
    17: (0.0, -0.00053164, 1.1706e-05, -1.3639e-07),
    18: (0.0, -0.0002393, 1.4046e-05, -1.5638e-07),
}  # fmt: skip


def rows(d5, d13, d20, d24, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (111.111, 1.4, 1.7985),  # 1
        (85.39, 4.303, 1.4931),
        (-1831.972, 0.1, None),
        (43.431, 4.988, 1.4931),
        (130.083, d5, None),  # 5
        (35.035, 1.2, 1.7545),
        (10.04, 4.791, None),
        (-96.605, 1.1, 1.7545),
        (15.175, 1.925, None),
        (25.398, 3.981, 1.84666),  # 10
        (-43.373, 1.258, None),
        (-15.932, 1.0, 1.48749),
        (-134.899, d13, None),
        (0.0, 0.6, None),
        (11.251, 2.129, 1.7545),  # 15
        (422.558, 4.585, None),
        (-39.509, 1.5, 1.70395),
        (12.891, 0.596, None),
        (12.874, 2.614, 1.48749),
        (-14.24, d20, None),  # 20
        (-8157.937, 0.8, 1.71649),
        (13.228, 0.445, None),
        (13.631, 1.919, 1.48749),
        (668.856, d24, None),
        (31.322, 1.691, 1.7985),  # 25
        (217.261, d26, None),
        (18.461, 4.643, 1.7985),
        (-11.955, 0.46, 1.83724),
        (21.532, 1.0, None),
        (0.0, 3.0, 1.5168),  # 30
        (0.0, d31, None),  # 31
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

"""Zoom lens, 25 elements, 5.2 to 46.8 mm, f/1.8 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 0.26  # no value depends on it

POSITIONS = {  # d17, d25, d28, d49
    1: (0.67, 38.97, 3.6, 6.174767),
    2: (14.54, 22.67, 6.03, 6.169584),
    3: (21.64, 14.5, 7.1, 6.17703),
    4: (35.73, 4.79, 2.71, 6.194884),
    5: (36.91, 5.56, 0.77, 6.173619),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (7.994, -1.64e-08, -6.238e-11, -5.429e-14, -3.622e-17),
}  # fmt: skip


def rows(d17, d25, d28, d49):
    """Surfaces 1 to 49: radius (0 is flat), thickness, index."""
    return [
        (133.567, 2.5, 1.77621),  # 1
        (31.225, 17.75, None),
        (-1863.383, 2.0, 1.73234),
        (84.678, 9.01, None),
        (-140.2, 2.0, 1.73234),  # 5
        (214.253, 0.2, None),
        (91.689, 10.05, 1.81255),
        (-107.116, 1.2, None),
        (972.68, 6.53, 1.48915),
        (-84.575, 10.05, None),  # 10
        (-330.168, 2.0, 1.81264),
        (42.954, 10.95, 1.49845),
        (-143.39, 0.2, None),
        (80.802, 10.0, 1.6052),
        (-74.791, 0.2, None),  # 15
        (46.624, 4.41, 1.73234),
        (89.951, d17, None),
        (36.638, 0.8, 1.88814),
        (13.78, 5.02, None),
        (-46.148, 0.8, 1.83945),  # 20
        (32.757, 2.78, None),
        (27.332, 4.18, 1.79191),
        (-33.589, 0.49, None),
        (-25.382, 0.8, 1.82017),
        (450.224, d25, None),  # 25
        (-29.318, 0.8, 1.77621),
        (57.089, 2.44, 1.85501),
        (-267.542, d28, None),
        (0.0, 1.2, None),
        (-345.052, 3.71, 1.50014),  # 30
        (-33.307, 0.15, None),
        (108.966, 3.4, 1.50349),
        (-66.285, 0.15, None),
        (46.492, 6.34, 1.50349),
        (-32.104, 1.2, 1.82017),  # 35
        (-525.239, 30.0, None),
        (157.757, 4.29, 1.51825),
        (-36.928, 0.15, None),
        (-92.667, 1.2, 1.88814),
        (21.383, 5.98, 1.51825),  # 40
        (-123.919, 0.15, None),
        (148.278, 6.42, 1.55099),
        (-19.56, 1.2, 1.81265),
        (-85.685, 0.15, None),
        (56.956, 5.2, 1.65223),  # 45
        (-41.016, 5.0, None),
        (0.0, 30.0, 1.60718),
        (0.0, 16.2, 1.51825),
        (0.0, d49, None),  # 49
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))

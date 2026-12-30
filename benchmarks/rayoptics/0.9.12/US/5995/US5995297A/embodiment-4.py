"""Zoom lens, 21 elements, 10 to 350 mm, f/2 to 3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.5  # no value depends on it

POSITIONS = {  # d8, d16, d19, d40
    1: (0.7, 117.58, 4.0, 8.577714),
    2: (50.73, 62.05, 9.49, 8.577202),
    3: (81.2, 26.81, 14.26, 8.57708),
    4: (102.02, 8.64, 11.61, 8.59102),
    5: (108.13, 13.22, 0.92, 8.603154),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (220.6, -4.706e-09, -7.537e-13, -8.844e-16, 2.191e-19),
    7: (-0.1362, -3.063e-08, -5.959e-12, 2.115e-15, -7.751e-19),
}  # fmt: skip


def rows(d8, d16, d19, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (-4936.075, 2.5, 1.83932),  # 1
        (162.964, 1.53, None),
        (185.106, 12.11, 1.43985),
        (-336.653, 0.25, None),
        (116.937, 15.29, 1.49845),  # 5
        (-377.042, 0.25, None),
        (103.823, 8.18, 1.48915),
        (268.086, d8, None),
        (140.048, 1.0, 1.82017),
        (19.197, 6.82, None),  # 10
        (-124.22, 6.48, 1.81264),
        (-18.406, 1.0, 1.82017),
        (79.566, 0.25, None),
        (30.35, 6.97, 1.57047),
        (-42.567, 1.0, 1.88815),  # 15
        (282.784, d16, None),
        (-44.889, 1.0, 1.80401),
        (57.767, 3.41, 1.93306),
        (957.007, d19, None),
        (0.0, 1.3, None),  # 20
        (1384.436, 5.25, 1.62286),
        (-51.145, 0.2, None),
        (110.714, 4.21, 1.52033),
        (-161.931, 0.2, None),
        (43.436, 9.1, 1.48915),  # 25
        (-61.248, 1.5, 1.83932),
        (91.884, 42.5, None),
        (-9205.397, 4.94, 1.52033),
        (-54.256, 0.7, None),
        (68.482, 1.5, 1.80401),  # 30
        (29.516, 6.45, 1.52032),
        (188.141, 0.33, None),
        (33.043, 7.87, 1.48915),
        (-67.049, 1.5, 1.79012),
        (122.181, 3.87, None),  # 35
        (-148.214, 2.04, 1.52033),
        (-125.9, 5.5, None),
        (0.0, 37.5, 1.60718),
        (0.0, 20.25, 1.51825),
        (0.0, d40, None),  # 40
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

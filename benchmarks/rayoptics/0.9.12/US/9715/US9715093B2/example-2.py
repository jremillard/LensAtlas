"""Zoom lens, 23 elements, 8.284 to 176.448 mm, f/1.86 to 2.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.41  # no value depends on it

POSITIONS = {  # d12, d19, d22, d25, d31
    1: (1.0, 3.124, 64.408, 9.887, 36.309),
    2: (46.772, 6.162, 6.048, 14.694, 41.051),
    3: (62.485, 1.224, 6.396, 1.052, 43.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-0.01357009, -6.9602057e-08, 9.7623781e-11, -4.7871767e-13, 9.4201269e-16, -1.0659628e-18, 7.3726243e-22, -3.0751761e-25, 7.1053868e-29, -6.9866751e-33),
    10: (0.0, -8.3669305e-08, 8.7093038e-11, -4.1732391e-13, 8.4940921e-16, -1.0191577e-18, 7.6831823e-22, -3.5951152e-25, 9.5904004e-29, -1.1185971e-32),
    13: (0.0, 5.9323703e-07, -1.101145e-08, 9.477792e-11, -1.2923764e-12, 3.1324061e-14, -4.0782384e-16, 2.5937402e-18, -7.9553394e-21, 9.439598e-24),
}  # fmt: skip


def rows(d12, d19, d22, d25, d31):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-243.86065, 2.4, 1.8061),  # 1
        (177.66564, 3.792, None),
        (283.34249, 10.828, 1.437),
        (-180.25079, 0.12, None),
        (264.997, 7.859, 1.43387),  # 5
        (-413.74587, 10.5, None),
        (206.28622, 8.013, 1.43387),
        (-460.65008, 0.12, None),
        (162.60466, 9.289, 1.53775),
        (-682.27905, 0.8, None),  # 10
        (70.28276, 5.299, 1.72916),
        (124.16732, d12, None),
        (109.96365, 1.06, 2.00069),
        (19.45589, 5.07, None),
        (-62.72298, 0.9, 1.883),  # 15
        (72.98998, 1.38, None),
        (-167.04654, 5.684, 1.89286),
        (-17.10952, 0.9, 1.90043),
        (1176.28395, d19, None),
        (69.4597, 3.925, 1.72047),  # 20
        (-45.32437, 0.9, 1.883),
        (-107.28789, d22, None),
        (-31.99193, 0.91, 1.79952),
        (48.26012, 3.006, 1.89286),
        (-177.36664, d25, None),  # 25
        (0.0, 2.133, None),
        (-305.34285, 3.373, 1.90043),
        (-50.9747, 0.12, None),
        (91.18834, 7.154, 1.62041),
        (-34.82607, 1.0, 1.95375),  # 30
        (-149.36795, d31, None),
        (207.4539, 4.442, 1.56384),
        (-51.5092, 2.0, None),
        (46.57739, 5.774, 1.48749),
        (-68.86356, 1.0, 1.95375),  # 35
        (55.07947, 1.585, None),
        (80.97612, 6.024, 1.48749),
        (-30.37079, 1.0, 1.95375),
        (-73.71938, 3.514, None),
        (78.10738, 3.919, 1.6398),  # 40
        (-78.1074, 0.3, None),
        (0.0, 1.32, 1.51633),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 10.767, None),  # 45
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

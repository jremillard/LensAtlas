"""Zoom lens, 22 elements, 8 to 160 mm, f/1.8 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 23
EPD = 0.4  # no value depends on it

POSITIONS = {  # d10, d19, d22, d43
    1: (1.24, 53.87, 4.5, 8.565121),
    2: (23.55, 27.99, 8.08, 8.557881),
    3: (42.0, 6.98, 10.63, 8.569066),
    4: (50.37, 3.91, 5.34, 8.558345),
    5: (52.22, 6.65, 0.74, 8.56896),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (1175.0, 8.321e-06, -8.121e-09, -2.063e-11, 3.227e-14),
    16: (0.3003, 1.321e-05, 2.226e-08, -1.237e-10, 1.82e-12),
}  # fmt: skip


def rows(d10, d19, d22, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (-209.135, 2.0, 1.81265),  # 1
        (197.53, 5.48, None),
        (428.796, 10.15, 1.43985),
        (-135.2, 7.18, None),
        (201.248, 8.51, 1.49845),  # 5
        (-277.953, 0.2, None),
        (98.823, 8.49, 1.62286),
        (2720.59, 0.2, None),
        (60.166, 6.49, 1.62286),
        (121.266, d10, None),  # 10
        (711.582, 0.8, 1.88815),
        (15.17, 5.99, None),
        (-809.88, 7.21, 1.81264),
        (-13.834, 0.8, 1.77621),
        (42.401, 0.2, None),  # 15
        (32.808, 4.87, 1.57047),
        (-45.854, 1.31, None),
        (-22.459, 0.8, 1.88815),
        (-52.494, d19, None),
        (-29.824, 0.8, 1.82017),  # 20
        (72.483, 2.31, 1.93306),
        (-262.925, d22, None),
        (0.0, 1.3, None),
        (912.463, 3.93, 1.62286),
        (-43.816, 0.15, None),  # 25
        (118.108, 3.42, 1.52033),
        (-90.208, 0.15, None),
        (58.769, 6.5, 1.52033),
        (-38.276, 1.15, 1.79012),
        (359.89, 34.0, None),  # 30
        (63.086, 5.5, 1.51825),
        (-47.504, 2.33, None),
        (-67.885, 1.15, 1.80401),
        (25.622, 6.23, 1.52032),
        (-134.526, 0.15, None),  # 35
        (72.667, 6.82, 1.48915),
        (-26.202, 1.15, 1.81078),
        (-111.229, 0.15, None),
        (47.231, 5.74, 1.52032),
        (-58.068, 4.5, None),  # 40
        (0.0, 30.0, 1.60718),
        (0.0, 16.2, 1.51825),
        (0.0, d43, None),  # 43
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

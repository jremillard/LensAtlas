"""Zoom lens, 21 elements, 8.5 to 127.5 mm, f/1.6 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 22
EPD = 0.42  # no value depends on it

POSITIONS = {  # d10, d18, d21, d42
    1: (0.46, 52.52, 4.0, 4.986885),
    2: (20.64, 29.74, 6.59, 4.99513),
    3: (40.72, 8.17, 8.08, 4.988448),
    4: (47.72, 5.43, 3.82, 4.989059),
    5: (49.26, 6.53, 1.18, 4.977224),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.03578, -1.627e-08, -5.321e-12, -1.087e-15, -2.958e-18),
    13: (0.0, 0.0, 0.0, 6.178e-11, 0.0),
}  # fmt: skip


def rows(d10, d18, d21, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (-229.113, 2.0, 1.81265),  # 1
        (159.491, 6.94, None),
        (219.26, 9.83, 1.43985),
        (-181.17, 7.33, None),
        (169.635, 8.51, 1.49845),  # 5
        (-322.717, 0.2, None),
        (113.335, 8.18, 1.62286),
        (-1254.113, 0.2, None),
        (61.427, 6.66, 1.62286),
        (128.8, d10, None),  # 10
        (45.711, 0.8, 1.83945),
        (16.31, 7.96, None),
        (-50.819, 0.8, 1.83945),
        (35.851, 2.53, None),
        (28.064, 5.77, 1.85501),  # 15
        (-47.799, 1.05, None),
        (-28.343, 0.8, 1.73234),
        (76.427, d18, None),
        (-28.166, 0.8, 1.77621),
        (39.757, 3.03, 1.85501),  # 20
        (-1635.084, d21, None),
        (0.0, 2.0, None),
        (1415.585, 4.65, 1.62286),
        (-38.108, 0.15, None),
        (102.609, 3.75, 1.51976),  # 25
        (-101.335, 0.15, None),
        (43.875, 8.13, 1.51976),
        (-35.46, 1.15, 1.79012),
        (127.261, 25.0, None),
        (83.834, 5.45, 1.51825),  # 30
        (-47.61, 0.15, None),
        (-293.743, 1.15, 1.83945),
        (22.534, 7.49, 1.50349),
        (-116.717, 0.15, None),
        (43.274, 7.47, 1.48915),  # 35
        (-27.718, 1.15, 1.83932),
        (1818.023, 0.15, None),
        (47.956, 6.17, 1.48915),
        (-40.583, 4.5, None),
        (0.0, 30.0, 1.60718),  # 40
        (0.0, 16.2, 1.51825),
        (0.0, d42, None),  # 42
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

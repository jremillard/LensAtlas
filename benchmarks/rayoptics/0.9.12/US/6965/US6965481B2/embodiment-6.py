"""Zoom lens, 25 elements, 10 to 440 mm, f/1.75 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.5  # no value depends on it

POSITIONS = {  # d8, d15, d25, d46
    1: (4.88, 178.94, 3.3, 7.997849),
    2: (93.03, 72.57, 21.52, 7.991877),
    3: (123.88, 2.98, 60.26, 7.987832),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 5.06e-08, 4.27e-12, 2.7e-14, -2.56e-17),
}  # fmt: skip


def rows(d8, d15, d25, d46):
    """Surfaces 1 to 46: radius (0 is flat), thickness, index."""
    return [
        (370.17, 5.5, 1.72311),  # 1
        (179.081, 0.47, None),
        (177.086, 21.52, 1.43496),
        (-738.246, 0.3, None),
        (179.834, 16.94, 1.43496),  # 5
        (-18484.355, 0.3, None),
        (136.803, 11.61, 1.49845),
        (299.938, d8, None),
        (2064.706, 2.0, 1.82017),
        (56.194, 4.93, None),  # 10
        (-200.836, 1.8, 1.77621),
        (58.527, 5.92, None),
        (-70.671, 1.8, 1.82017),
        (47.059, 7.61, 1.93306),
        (-741.457, d15, None),  # 15
        (-3286.891, 6.09, 1.50014),
        (-100.506, 0.3, None),
        (181.499, 2.5, 1.65223),
        (80.299, 11.32, 1.59143),
        (-160.387, 0.2, None),  # 20
        (153.942, 11.39, 1.60548),
        (-78.774, 2.5, 1.85501),
        (-210.812, 0.2, None),
        (126.354, 7.22, 1.48915),
        (-511.899, d25, None),  # 25
        (0.0, 3.2, None),
        (-61.995, 1.8, 1.79013),
        (27.859, 5.1, 1.81266),
        (95.165, 5.38, None),
        (-36.96, 1.6, 1.73234),  # 30
        (61.07, 13.54, 1.59911),
        (-42.108, 10.38, None),
        (-161.981, 6.3, 1.77621),
        (-78.477, 8.0, None),
        (122.002, 6.76, 1.48915),  # 35
        (-60.053, 3.0, None),
        (-251.658, 2.2, 1.83932),
        (35.54, 6.45, 1.50349),
        (-139.587, 2.65, None),
        (638.436, 5.93, 1.55099),  # 40
        (-36.259, 2.2, 1.81265),
        (-97.233, 0.2, None),
        (101.2, 5.15, 1.51977),
        (-76.148, 5.0, None),
        (0.0, 50.0, 1.51825),  # 45
        (0.0, d46, None),  # 46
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

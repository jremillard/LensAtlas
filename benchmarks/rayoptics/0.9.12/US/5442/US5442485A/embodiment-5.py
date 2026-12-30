"""Zoom lens, 18 elements, 29.275 to 194.909 mm, f/4.65 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d18, d24, d34, d36
    1: (1.0, 20.508, 14.344, 7.919, 0.758, 40.151206),
    2: (13.407, 11.975, 8.992, 5.16, 24.337, 40.116109),
    3: (39.563, 3.148, 1.0, 1.0, 36.647, 40.169906),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 1.5025e-06, 6.7694e-09, -1.3059e-11, 1.0743e-13),
    33: (0.0, -3.1782e-05, -5.9515e-08, 1.3714e-10, -2.015e-12),
}  # fmt: skip


def rows(d6, d14, d18, d24, d34, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (112.7236, 1.0, 1.84666),  # 1
        (62.8563, 0.3766, None),
        (67.6458, 5.35, 1.6968),
        (1785.8395, 0.1, None),
        (57.8493, 5.7892, 1.497),  # 5
        (628.7941, d6, None),
        (12884.0401, 1.0, 1.83481),
        (27.4022, 2.9371, None),
        (145.5121, 1.0, 1.83481),
        (36.4759, 0.15, None),  # 10
        (34.8456, 4.1813, 1.84666),
        (-103.4639, 0.1, None),
        (-105.3854, 1.0, 1.795),
        (41.6391, d14, None),
        (-37.5722, 1.0, 1.589),  # 15
        (27.2742, 2.3928, 1.80518),
        (2858.476, 1.0133, None),
        (0.0, d18, None),
        (38.1813, 2.4405, 1.6583),
        (1943.2934, 0.1, None),  # 20
        (31.9335, 4.0346, 1.497),
        (-53.2192, 0.8036, None),
        (-32.4836, 1.0, 1.84666),
        (376.412, d24, None),
        (25.3004, 5.6235, 1.54072),  # 25
        (-58.6972, 0.15, None),
        (34.9515, 1.0, 1.83481),
        (16.5988, 0.3738, None),
        (17.7112, 3.4369, 1.497),
        (38.3591, 0.55, None),  # 30
        (39.6764, 2.2375, 1.74),
        (162.2746, 1.6873, None),
        (-91.5226, 4.5889, 1.7432),
        (47.0749, d34, None),
        (36.8204, 1.9072, 1.497),  # 35
        (45.1468, d36, None),  # 36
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

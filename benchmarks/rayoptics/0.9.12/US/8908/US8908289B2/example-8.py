"""Miniature camera lens, 5 elements, 4.942 mm, f/2.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.6100033, 0.0, 0.02333229, 0.0, -0.002290774, 0.0, -0.0001226842, 0.0, -8.751085e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.1858954, 0.0, 0.0277063, 0.0, -0.000939739, 0.0, -0.0001342802, 0.0, -0.0001187536, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.4095078, -0.00355107, 0.009750398, -0.004480356, 0.004491641, 0.00319369, -0.01277577, 0.0002214175, 0.0159863, -0.000190633, -0.01075651, -0.0003273244, 0.003855997, 0.0003072908, -0.0006990176),
    4: (8.99999999993e-06, -0.007894105, -0.006131428, -0.004863263, 0.01044505, 0.005967595, 4.178053e-05, -0.004074298, -0.001413633, 0.0001155507, 0.0005806046, -0.0002775073, 0.0001568898, 0.0, 0.0),
    6: (-0.93767572, 0.0, -0.02284615, 0.0, 0.09551314, 0.0, -0.06226576, 0.0, -0.02913303, 0.0, 0.02851767, 0.0, 0.08952182, 0.0, -0.099263),
    7: (-0.8160796, 0.0, -0.08308892, 0.0, 0.1694078, 0.0, -0.1205523, 0.0, 0.07983123, 0.0, -0.02944448, 0.0, -0.008160941, 0.0, 0.006302686),
    8: (-0.390168, 0.0, -0.1328684, 0.0, 0.0782898, 0.0, -0.04282315, 0.0, 0.009522967, 0.0, 0.001656872, 0.0, -0.001244773, 0.0, -8.422829e-05),
    9: (-0.9999947, 0.0, -0.02112957, 0.0, -0.01633804, 0.0, 0.0159433, 0.0, -0.004583704, 0.0, -0.001310706, 0.0, 0.0008568111, 0.0, -0.0001329612),
    10: (-36.00001, 0.0, -0.1659958, 0.0, 0.04824229, 0.0, -0.004288711, 0.0, -0.0005561116, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-26.70001, 0.0, -0.08289319, 0.0, 0.01242663, 0.0, -0.0004426176, 0.0, -0.0001858556, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.1068, 0.6, 1.6317),  # 1
    (-11.7019, 0.2, None),
    (1.7034, 1.427, 1.5311),
    (-11.2437, 0.35, None),
    (0.0, 0.263, None),  # 5
    (-2.1652, 0.508, 1.6317),
    (658.4209, 0.336, None),
    (2.5071, 0.683, 1.5311),
    (42.2287, 0.613, None),
    (-8.3069, 0.516, 1.5311),  # 10
    (3.3057, 0.5, None),
    (0.0, 0.15, 1.5168),
    (0.0, 0.208, None),  # 13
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

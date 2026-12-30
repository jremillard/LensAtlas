"""Camera lens, 6 elements, 4.57 mm, f/1.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0079, -0.0050263, 0.033461, -0.092938, 0.15159, -0.13381, 0.047352, 0.012293, -0.014791, 0.0030526),
    3: (0.0, -0.033674, 0.014209, -0.11702, 0.39637, -0.77646, 0.93089, -0.67594, 0.272, -0.046432),
    4: (30.2176, -0.056826, 0.083535, -0.3065, 1.1589, -2.4714, 3.1697, -2.4325, 1.032, -0.18565),
    5: (2.7171, -0.014124, 0.029423, 0.16995, -0.76358, 2.2707, -4.0835, 4.3731, -2.5768, 0.65583),
    6: (-99.0, -0.013417, -0.28739, 1.6391, -6.348, 15.143, -22.712, 20.859, -10.729, 2.3734),
    7: (99.0, -0.0040249, -0.29192, 1.1564, -3.1936, 5.5829, -6.3542, 4.5722, -1.8847, 0.33902),
    8: (0.0, -0.060643, -0.22429, 0.63448, -1.0568, 1.1147, -0.77629, 0.37421, -0.11991, 0.017903),
    9: (0.0, -0.028299, -0.27118, 0.68257, -1.0022, 0.94651, -0.54737, 0.18376, -0.032467, 0.0022893),
    10: (-72.7749, 0.062862, -0.090847, -0.028835, 0.12275, -0.11924, 0.060964, -0.017567, 0.0026873, -0.00016958),
    11: (81.4766, 0.096394, -0.11471, 0.057029, -0.016371, 0.002008, 0.00022758, -0.00011156, 1.4024e-05, -6.1845e-07),
    12: (-0.6844, -0.11902, 0.01304, 0.0034704, -0.001249, 0.00020285, -2.3005e-05, 1.8799e-06, -9.4568e-08, 2.0933e-09),
    13: (-1.0013, -0.16814, 0.07413, -0.029544, 0.0082045, -0.0014843, 0.00017071, -1.1992e-05, 4.6915e-07, -7.8553e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5752, None),  # 1
    (1.6072, 0.8137, 1.55),
    (5.1741, 0.1278, None),
    (21.4708, 0.25, 1.67),
    (6.9184, 0.2608, None),  # 5
    (-333.3333, 0.3211, 1.55),
    (-33.118, 0.1291, None),
    (173.2063, 0.2673, 1.65),
    (500.0, 0.5167, None),
    (16.4179, 0.6506, 1.67),  # 10
    (31.0357, 0.1544, None),
    (3.5375, 0.7724, 1.64),
    (1.8103, 0.4169, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4118, None),  # 15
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

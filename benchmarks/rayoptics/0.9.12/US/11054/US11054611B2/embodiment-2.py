"""Miniature camera lens, 6 elements, 3.94 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0611, -0.0025128, 0.010375, -0.014817, -0.018752, 0.092366, -0.15014, 0.12369, -0.053214, 0.0092238),
    2: (-97.6212, -0.080798, 0.22813, -0.35527, 0.26513, 0.046676, -0.31684, 0.30669, -0.135, 0.023604),
    3: (-8.3818, -0.16177, 0.38785, -0.21085, -1.141, 4.009, -6.5285, 6.0714, -3.081, 0.66605),
    4: (-1.4864, -0.094374, 0.17667, 0.74134, -5.2303, 16.894, -32.604, 38.262, -25.177, 7.1684),
    5: (-88.9467, -0.073021, -0.1194, 1.116, -6.7096, 22.685, -46.67, 57.403, -38.917, 11.21),
    6: (96.1952, -0.10062, -0.16232, 0.94181, -3.4414, 7.2742, -9.8883, 8.418, -4.0335, 0.83105),
    7: (-92.0913, -0.19007, 0.098035, -0.22234, 0.58901, -0.98827, 0.54843, 0.39398, -0.53643, 0.15485),
    8: (-99.0, -0.19516, 0.18358, -0.51331, 1.1398, -1.5116, 1.2088, -0.56316, 0.13987, -0.014281),
    9: (-95.2008, -0.086024, 0.044738, -0.28325, 0.55768, -0.6198, 0.43011, -0.18582, 0.045481, -0.0047438),
    10: (-5.467, -0.060167, 0.062902, -0.16749, 0.19309, -0.11159, 0.037176, -0.0073988, 0.00082905, -4.0681e-05),
    11: (-6.0075, -0.079397, -0.10258, 0.14645, -0.073022, 0.019951, -0.0032797, 0.00032384, -1.7679e-05, 4.082e-07),
    12: (-15.1161, -0.10438, 0.049213, -0.014879, 0.0016292, 0.00045133, -0.00021122, 3.5702e-05, -2.8058e-06, 8.3608e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5603, 0.7763, 1.55),  # 1
    (11.1371, 0.0739, None),
    (4.2724, 0.19, 1.67),
    (2.2799, 0.3074, None),
    (10.8356, 0.4084, 1.54),  # 5
    (25.0856, 0.1667, None),
    (-14.7861, 0.3668, 1.67),
    (6500.5456, 0.2344, None),
    (17.825, 0.7246, 1.55),
    (-1.1799, 0.2377, None),  # 10
    (-1.8933, 0.295, 1.54),
    (1.8258, 0.2251, None),
    (0.0, 0.1137, 1.52),
    (0.0, 0.595, None),  # 14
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

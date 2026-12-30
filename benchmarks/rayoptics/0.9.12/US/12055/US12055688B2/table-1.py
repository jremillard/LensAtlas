"""Wide-angle lens, 5 elements, 3.24 mm, f/2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.4074, -0.034581, 0.48154, -7.5267, 63.149, -329.19, 1066.6, -2095.4, 2284.3, -1060.8, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-99.0, -0.16089, 0.43791, -3.8238, 22.491, -92.773, 238.19, -355.13, 276.13, -84.26, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (40.6231, -0.082356, 0.68276, -3.3433, 17.685, -75.919, 208.24, -332.49, 283.26, -100.19, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (6.9145, -0.054867, 0.65503, -2.1859, 8.3196, -28.033, 63.297, -84.384, 61.036, -18.895, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (6.7808, -0.4173, 3.8489, -63.739, 715.66, -5494.8, 29735.0, -115760.0, 327520.0, -673680.0, 996380.0, -1031900.0, 709970.0, -291460.0, 54013.0),
    7: (-68.4082, -0.15265, -0.30218, 5.5958, -52.873, 310.49, -1230.6, 3429.0, -6851.6, 9864.8, -10147.0, 7271.3, -3447.9, 972.29, -123.47),
    8: (5.0715, -0.0089519, -0.52696, 3.6895, -19.71, 73.873, -198.43, 386.75, -547.27, 559.25, -407.21, 205.53, -68.199, 13.356, -1.1681),
    9: (-1.0277, 0.20442, -1.0043, 4.5646, -15.596, 37.025, -61.349, 71.908, -60.069, 35.816, -15.13, 4.429, -0.85579, 0.098338, -0.0050964),
    10: (44.7338, -0.1195, -0.35791, 0.94494, -1.3706, 1.3894, -0.99817, 0.50936, -0.18541, 0.048147, -0.0088353, 0.0011181, -9.2769e-05, 4.5402e-06, -9.9329e-08),
    11: (-0.9657, -0.37239, 0.13453, 0.15586, -0.34775, 0.34101, -0.21291, 0.091862, -0.028196, 0.0062011, -0.00096907, 0.00010491, -7.47e-06, 3.1429e-07, -5.9147e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5688, 0.5067, 1.55),  # 1
    (55.5185, 0.0878, None),
    (17.3966, 0.21, 1.68),
    (3.3766, 0.1648, None),
    (0.0, 0.0844, None),  # 5
    (5.8824, 0.3599, 1.55),
    (5.124, 0.3342, None),
    (-6.6407, 0.7059, 1.55),
    (-1.1058, 0.374, None),
    (16.9639, 0.4221, 1.54),  # 10
    (1.1057, 0.328, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4544, None),  # 13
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

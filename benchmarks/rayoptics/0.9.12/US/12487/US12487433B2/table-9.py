"""Wide-angle lens, 7 elements, 1.7135 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.086  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.201764, -0.14449, 0.100714, -0.05395, 0.020062, -0.00474, 0.000635, -3.61e-05, 0.0),
    2: (0.0, 0.344568, 0.012452, -1.09042, 4.84509, -11.0888, 14.44402, -10.0767, 2.871513, 0.0),
    3: (88.17435, 0.018722, -0.31325, 0.824066, -2.86279, 7.227888, -12.0071, 11.97115, -5.12203, 0.0),
    4: (80.24043, 0.2465, -0.82947, 8.956992, -83.1602, 557.7787, -2405.6, 6465.303, -9833.64, 6581.359),
    6: (26.2211, 0.058977, 3.117481, -98.0276, 1484.873, -13817.6, 80399.33, -285320.0, 565013.2, -478984.0),
    7: (0.884957, -0.05768, 1.571364, -16.7092, 129.3227, -657.182, 2139.874, -4274.09, 4765.808, -2276.15),
    8: (-93.4728, -0.09415, -0.68474, 1.203981, 5.210585, -43.8169, 145.9596, -259.79, 238.0675, -88.5406),
    9: (0.0, -0.37801, 0.288657, -0.0717, -0.59367, 1.543654, -1.3829, -0.12528, 0.546043, 0.0),
    10: (-29.7565, 0.016958, -0.07362, 0.394133, -0.82106, 0.954887, -0.63057, 0.17644, 0.006362, 0.0),
    11: (-93.4837, 0.037375, -0.70821, 2.257195, -4.18235, 4.492446, -2.60793, 0.624501, 0.0, 0.0),
    12: (12.56768, 0.172402, -0.70014, 1.311002, -0.17691, -2.43649, 2.643539, -0.04911, -1.2065, 0.482935),
    13: (-0.71232, 0.217742, -0.25165, 0.433353, -0.89021, 3.030066, -5.63253, 5.256957, -2.41292, 0.436787),
    14: (-23.7388, -0.33443, -0.50322, 2.056186, -3.29479, 3.205813, -2.1187, 0.95541, -0.26091, 0.031508),
    15: (-3.59613, -0.39886, 0.481178, -0.39022, 0.213262, -0.07959, 0.020012, -0.00326, 0.000317, -1.46e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.569, 0.701, 1.5334),  # 1
    (6.62, 0.462, None),
    (-14.913, 0.451, 1.6199),
    (-5.642, 0.139, None),
    (0.0, -0.014, None),  # 5
    (6.904, 0.616, 1.5334),
    (-1.05, 0.002, None),
    (3.192, 0.222, 1.658),
    (1.401, 0.171, None),
    (2.712, 0.4, 1.5334),  # 10
    (3.934, 0.2, None),
    (-4.134, 0.6, 1.5334),
    (-0.916, 0.13, None),
    (1.781, 0.389, 1.6199),
    (0.683, 0.295, None),  # 15
    (0.0, 0.11, 1.517),
    (0.0, 0.4, None),  # 17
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

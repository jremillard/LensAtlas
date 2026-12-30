"""Miniature camera lens, 5 elements, 3.72 mm, f/2.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-15.36459, -0.1742944, 2.375746, -3.137401, -14.84031, 74.12212, -121.076, 27.86421, 88.02861, 3.089445, 153.8738, -738.7355, 522.7366, 388.6375, -401.9144),
    2: (-59.62706, -0.1235195, 0.4766374, 0.1657003, -13.94453, 57.29906, -90.45202, 12.72073, 101.6182, -34.06681, -57.00989, -51.19646, -10.21273, 254.6035, -177.2008),
    3: (-96.65387, 0.1675156, -2.014356, 2.734886, 13.6871, -41.49934, -66.84536, 614.1178, -1584.343, 2076.281, -971.0206, -1305.335, 2635.299, -1890.515, 519.7787),
    4: (5.802959, 0.07138747, -0.9746571, 1.319744, 6.000803, -18.70282, 16.45361, 4.401971, 10.15102, -64.77797, 51.95051, 5.179783, 42.96229, -100.6696, 46.56333),
    5: (-101.0, -0.01450761, 1.182768, -5.184698, 5.320197, 10.74348, -38.42348, 59.10951, -63.58512, 62.04387, -106.3402, 200.3205, -209.1364, 101.2719, -17.2451),
    6: (-3.124903, 0.02353303, -0.4332807, -0.02298966, 0.4034791, 1.613984, -4.487961, -1.245958, 13.03564, -8.387129, -8.278668, 6.826757, 4.176736, -3.194596, -0.08635598),
    7: (-100.5514, -0.2327602, 0.857106, -3.70843, 3.489211, 9.171945, -20.68029, -7.00372, 42.48842, -22.21943, 0.163163, -29.65275, 38.65015, -10.38228, -1.564753),
    8: (-12.1465, -0.7535719, 0.4389932, 0.07222134, -0.6278086, 0.8646616, -0.1761564, -2.109263, 4.143717, -3.285049, 0.8914058, 0.3747649, -0.3660854, 0.1109534, -0.01258762),
    9: (-35.43509, -0.5508807, -0.948217, 1.276275, 1.111641, -1.540432, -0.09537622, 0.3806414, 0.1710542, -0.1145447, -0.1074698, 0.08710937, -0.01647467, -0.001358908, 0.0005198454),
    10: (-4.360501, -0.1611343, -1.031611, 1.725343, -0.5492365, -0.01197511, -0.9577544, 1.251834, -0.5077458, 0.006089544, 0.02743957, 0.007206732, -0.003529036, -0.0005586527, 0.0002250793),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1916, 0.4262, 1.533914),  # 1
    (10.0326, 0.1287, None),
    (-2.3603, 0.35, 1.633506),
    (-42.8398, 0.0999, None),
    (1.9172, 0.3998, 1.533914),  # 5
    (4.5163, 0.7136, None),
    (5.9361, 0.4999, 1.533914),
    (1.2836, 0.1, None),
    (1.7604, 0.3998, 1.533914),
    (1.9466, 0.4, None),  # 10
    (0.0, 0.1, 1.51633),
    (0.0, 0.274603, None),  # 12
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

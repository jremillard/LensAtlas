"""Projection lens with an image inside, 23 elements, 4.63 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (0.0, 0.00190619453, -0.000395764342, 3.66328881e-05, 1.78919716e-06, -4.36343346e-07, 1.38535397e-08, 1.25052875e-09, -9.16509111e-11, -5.19676916e-13, 2.11636512e-13, -3.94929389e-15, -2.19440182e-16, 8.30044149e-18, 6.89877752e-20, -6.65802094e-21, 4.21495427e-23, 1.96968905e-24, -2.67730424e-26),
    4: (-1.598339733, 0.00211598116, -0.000475092928, 4.10359235e-05, 1.58950366e-06, -2.28162357e-07, -8.14059571e-09, 9.76383471e-10, 1.53917661e-11, -2.11042644e-12, -2.27683595e-14, 2.67311865e-15, 3.26596921e-17, -2.02012554e-18, -3.49339193e-20, 8.37110599e-22, 2.11501358e-23, -1.47932574e-25, -5.19706411e-27),
    23: (-2.11870842, 0.0, 0.000142519056, -1.98022863e-05, 1.39469058e-06, 1.05709969e-07, -1.65686835e-08, -4.29853973e-10, 9.05705644e-11, 1.36851479e-12, -2.57109992e-13, -9.42766682e-15, 6.21607996e-16, 3.73089342e-17, -1.56412518e-18, -6.22524164e-20, 2.4556273e-21, 3.69570345e-23, -1.50385101e-24),
    24: (-2.0436436, 0.0, 0.00014014629, -1.29768358e-05, -3.38628321e-09, 2.25565767e-07, -1.21482952e-08, -1.66405721e-09, 1.21364329e-10, 5.82704856e-12, -5.36540603e-13, -1.11840449e-14, 1.33447922e-15, 1.19751396e-17, -1.96732812e-18, -6.28222168e-21, 1.6183193e-21, 9.2118952e-25, -5.73149444e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (49.0202, 2.0009, 1.7725),  # 1
    (27.2177, 3.8083, None),
    (0.0, 2.0005, 1.58313),
    (25.0, 3.5037, None),
    (25.4501, 1.2, 1.84666),  # 5
    (17.5678, 4.7329, None),
    (32.4789, 1.1, 1.7725),
    (12.6389, 14.5713, None),
    (-17.7556, 1.8006, 1.48749),
    (-48.6749, 1.9577, None),  # 10
    (-17.6053, 5.2593, 1.51742),
    (-20.4046, 2.2655, None),
    (92.1304, 6.3517, 1.8061),
    (-71.6634, 3.8334, None),
    (98.7208, 2.991, 1.7432),  # 15
    (-107.0506, 35.0956, None),
    (34.9374, 12.9781, 1.497),
    (-24.8173, 1.3015, 1.84666),
    (106.6003, 0.101, None),
    (50.5182, 1.2923, 1.84666),  # 20
    (28.7914, 17.0091, 1.497),
    (-33.423, 6.6194, None),
    (-33.1051, 3.1385, 1.58313),
    (-28.1405, 13.0827, None),
    (72.4421, 9.9636, 1.80518),  # 25
    (-143.6659, 102.6638, None),
    (48.8217, 1.5003, 1.84666),
    (25.6921, 6.967, 1.801),
    (-5954.2376, 18.934, None),
    (139.0588, 0.9231, 1.84666),  # 30
    (25.0858, 7.9683, 1.5168),
    (-100.4339, 1.7701, None),
    (62.1521, 2.4857, 1.80518),
    (-1224.9959, 0.0, None),
    (0.0, 14.9361, None),  # 35
    (-20.7568, 0.9231, 1.7725),
    (24.8043, 5.8984, 1.497),
    (-32.671, 3.7259, None),
    (114.1082, 7.9649, 1.497),
    (-23.4897, 2.0001, None),  # 40
    (113.4435, 3.3892, 1.84666),
    (-180.5251, 12.718, None),
    (0.0, 26.05, 1.51633),
    (0.0, 0.0, None),  # 44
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
out["f"] = abs(focal_length(lens))
print(json.dumps(out))

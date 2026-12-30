"""Miniature camera lens, 6 elements, 1.2 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.43669, 0.0, -0.87039, 0.0, 4.639, 0.0, -112.37, 0.0, -569.77, 0.0, 1087.1, 0.0, 134550.0, 0.0, -1423300.0),
    2: (10.0, 0.0, -2.4049, 0.0, 67.181, 0.0, -1108.8, 0.0, 2871.0, 0.0, 47107.0, 0.0, -438940.0, 0.0, 1096900.0),
    3: (10.0, -0.10325, -0.50143, -31.878, 456.89, -2061.4, 4876.5, -9544.9, 11959.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-2.1351, 0.107, -4.325, 25.25, 21.09, -89.438, -160.4, -1347.2, 5602.3, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -0.1626, -3.0048, -6.5493, 23.052, 34.44, -109.97, -234.23, 168.39, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-12.973, -0.23462, -2.2218, 2.8069, -5.4398, -51.564, 174.1, 513.03, -1842.8, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -0.22733, -3.924, -12.962, 128.28, 70.305, -2514.7, 7816.0, -8093.2, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (10.0, 1.6881, -14.925, 33.55, -22.143, -6.5509, 47.221, -41.456, 30.981, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.24606, 3.0559, 1.6847, -24.831, 6.8605, 134.3, -193.85, -217.09, 73.053, 1364.6, -1323.8, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.79859, 10.054, -10.143, -34.201, 19.66, 51.22, 43.582, -34.51, -233.31, 196.23, 0.0, 0.0, 0.0, 0.0),
    11: (-12.0, 0.0, -2.8984, 0.0, 7.3675, 0.0, -3.0261, 0.0, -8.3237, 0.0, 0.97743, 0.0, 7.5111, 0.0, 0.0),
    12: (-3.5343, -1.5655, 1.4746, 1.2127, -4.8035, 5.0169, -9.4686, 11.259, 0.41156, -5.7748, 1.2174, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.499, 0.218, 1.535),  # 1
    (33.487, 0.027, None),
    (51.94, 0.079, 1.636),
    (1.036, 0.099, None),
    (1.238, 0.106, 1.535),  # 5
    (1.727, 0.083, None),
    (-1.909, 0.099, 1.636),
    (-1.607, 0.086, None),
    (-1.309, 0.153, 1.535),
    (-0.755, 0.031, None),  # 10
    (0.477, 0.19, 1.535),
    (0.27, 0.15, None),
    (0.0, 0.027, 1.518),
    (0.0, 0.151, None),  # 14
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

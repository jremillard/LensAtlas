"""Miniature camera lens, 6 elements, 3.8 mm, f/2.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-1.5055, 0.062319, 0.41416, -3.6853, 20.344, -68.618, 143.25, -180.55, 125.73, -37.186),
    5: (17.9285, -0.1638, -0.02678, 3.2074, -20.832, 78.29, -186.15, 266.34, -205.68, 65.099),
    6: (-99.0, -0.15739, 0.30344, 1.6982, -13.335, 51.186, -123.71, 181.12, -142.37, 45.328),
    7: (17.1731, -0.04985, 0.35388, -0.98071, 6.4661, -33.97, 104.42, -183.83, 174.82, -69.139),
    8: (-99.0, -0.44044, 1.6204, -13.795, 74.868, -259.79, 567.97, -758.24, 563.68, -177.57),
    9: (-99.0, -0.36857, 0.97481, -5.6509, 21.974, -55.702, 90.026, -89.431, 49.789, -11.807),
    10: (-99.0, -0.12461, 0.24115, -0.80189, 1.8433, -2.6255, 2.3135, -1.2416, 0.37259, -0.04778),
    11: (-14.478, -0.22942, 0.34985, -0.53907, 0.70741, -0.57311, 0.27674, -0.0793, 0.012632, -0.00087),
    12: (-96.5404, -0.53837, 0.43729, -0.20672, 0.068654, -0.01633, 0.002691, -0.00029, 1.8e-05, -5e-07),
    13: (-8.4789, -0.23581, 0.17343, -0.08687, 0.030706, -0.0076, 0.001272, -0.00014, 8.24e-06, -2.2e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2, 1.52),  # 1
    (0.0, 0.5, None),
    (0.0, -0.2968, None),
    (1.3449, 0.5065, 1.55),
    (5.9586, 0.045, None),  # 5
    (34.8684, 0.2312, 1.68),
    (4.5959, 0.3576, None),
    (25.4397, 0.2541, 1.55),
    (8.6256, 0.4158, None),
    (-48.9899, 0.4976, 1.55),  # 10
    (-2.2664, 0.8376, None),
    (3.1457, 0.32, 1.54),
    (1.0189, 0.2921, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3824, None),  # 15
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

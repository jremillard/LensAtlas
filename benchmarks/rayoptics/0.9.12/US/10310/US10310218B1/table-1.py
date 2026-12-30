"""Miniature camera lens, 6 elements, 4.122 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.19764, 0.010728, -0.0022647, -0.0026175, 0.015602, -0.0022161, 0.0045575, -0.015246),
    2: (15.814, -0.14198, 0.12193, -0.015866, -0.035931, -0.013847, -0.018019, 0.0016854),
    3: (24.827, -0.15869, 0.16817, -0.063802, -0.03198, -0.0012193, 0.00066633, -0.012362),
    4: (5.1708, -0.050427, 0.079203, -0.02907, 0.01245, -0.038371, 0.040887, -0.014786),
    5: (0.0, -0.042402, -0.0058674, -0.010941, -0.018316, 0.022932, -0.027295, 0.017164),
    6: (1.2708, -0.069713, -0.015588, -0.00097444, 0.00092995, -0.01323, 0.0093003, -0.003159),
    7: (-13.929, -0.13072, 0.073913, -0.011027, 0.00010009, 0.0018818, -0.0017139, 2.9374e-05),
    8: (-113.84, -0.11947, 0.060322, -0.0011052, -0.0021343, -0.00032283, 0.00011211, -9.1206e-07),
    9: (-2.095, -0.06364, 0.0012537, -0.0003298, -0.00094593, 0.00057364, -0.00019462, 2.2689e-05),
    10: (-1000.5, 0.038359, -0.032008, 0.0089669, -0.0015552, 0.00017781, -1.5839e-05, 8.6971e-07),
    11: (-1.7115, 0.022488, -0.015631, 0.0058276, -0.00098877, 8.9824e-05, -4.2308e-06, 7.5845e-08),
    12: (-127.93, 0.0055425, -0.0082944, 0.0026517, -0.00051161, 5.2719e-05, -2.6618e-06, 5.8151e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.779, 0.472, 1.5439),  # 1
    (5.953, 0.066, None),
    (7.026, 0.356, 1.7174),
    (3.296, 0.297, None),
    (19.301, 0.479, 1.713),  # 5
    (-4.38, 0.205, None),
    (-3.653, 0.55, 1.6355),
    (-15.587, 0.37, None),
    (2.657, 0.571, 1.5352),
    (-35.504, 0.853, None),  # 10
    (-1.303, 0.198, 1.5352),
    (-11.032, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.139, None),  # 14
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

"""Miniature camera lens, 7 elements, f/1.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0628, 0.0139, 0.0094, -0.0141, 0.0168, -0.0121, 0.0052, -0.0012, 0.0001, 0.0),
    2: (10.994, -0.0496, 0.0432, -0.0268, 0.0108, -0.0042, 0.0015, -0.0004, 3e-05, 0.0),
    4: (-1.5785, -0.0696, 0.0645, 0.0114, -0.0726, 0.0789, -0.0411, 0.0103, -0.0006, 0.0),
    5: (0.0, -0.025, 0.0128, -0.0683, 0.1144, -0.1136, 0.0622, -0.0169, 0.0018, 0.0),
    6: (-95.0, -0.0612, -0.0021, 0.0182, -0.0574, 0.0781, -0.0583, 0.0229, -0.0037, 0.0),
    7: (0.0, -0.1305, 0.0429, -0.1213, 0.1851, -0.1579, 0.0797, -0.0225, 0.0028, 0.0),
    8: (0.0, -0.1024, 0.076, -0.1473, 0.1804, -0.1345, 0.0601, -0.015, 0.0016, 0.0),
    9: (0.0, -0.1299, 0.161, -0.1553, 0.1065, -0.0538, 0.0179, -0.0035, 0.0003, 0.0),
    10: (3.6183, -0.1952, 0.1484, -0.1106, 0.0696, -0.0319, 0.0091, -0.0014, 9e-05, 0.0),
    11: (-19.534, -0.0262, -0.0142, 0.0017, 0.002, -0.0013, 0.0003, -3e-05, 6e-07, 0.0),
    12: (-0.7774, 0.0934, -0.0701, 0.0245, -0.0058, 0.0012, 0.0002, 2e-05, -7e-07, 0.0),
    13: (-17.906, -0.104, 0.0087, 0.0102, -0.0036, 0.0006, -5e-05, 2e-06, -4e-08, 0.0),
    14: (-0.5975, -0.11, 0.0366, -0.009, 0.0016, -0.0002, 2e-05, -2e-06, 6e-08, -1.12e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0536, 0.9035, 1.546),  # 1
    (8.699, 0.121, None),
    (5.7984, 0.23, 1.669),
    (3.2822, 0.372, None),
    (18.2423, 0.502, 1.546),  # 5
    (-30.8318, 0.1292, None),
    (9.4556, 0.26, 1.669),
    (6.8529, 0.2842, None),
    (114.7177, 0.3399, 1.669),
    (7.7503, 0.2357, None),  # 10
    (3.8296, 0.8015, 1.546),
    (-2.3157, 0.5095, None),
    (-2.7231, 0.38, 1.546),
    (2.7638, 0.1236, None),
    (0.0, 0.11, 1.519),  # 15
    (0.0, 0.686, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))

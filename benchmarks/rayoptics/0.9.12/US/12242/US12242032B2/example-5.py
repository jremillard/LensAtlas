"""Miniature camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-7.5196, 0.0476, -0.039, 0.0108, -0.0002, -0.006, 0.0045, -0.0012, 0.0001, 0.0),
    2: (-19.661, -0.0106, -0.0481, 0.0183, 0.0105, -0.0109, 0.0039, -0.0006, 3e-05, 0.0),
    3: (0.042, -0.0249, -0.0196, 0.0094, 0.0041, 0.0108, -0.014, 0.0056, -0.0008, 0.0),
    4: (0.0, 0.0098, -0.0507, 0.0341, 0.0229, -0.0518, 0.0341, -0.0103, 0.0012, 0.0),
    5: (-5.6502, -0.0476, 0.0152, -0.0398, 0.11, -0.1327, 0.082, -0.0252, 0.0031, 0.0),
    6: (0.5327, -0.067, 0.0583, -0.0705, 0.0922, -0.0854, 0.0499, -0.0161, 0.0024, 0.0),
    7: (0.0, -0.0158, -0.0083, -0.0305, 0.0756, -0.0736, 0.035, -0.0077, 0.0005, 0.0),
    8: (0.0, -0.0099, -0.0427, 0.0077, 0.0285, -0.0272, 0.01, -0.0013, 0.0, 0.0),
    9: (-44.395, 0.1048, -0.1251, 0.08, -0.0437, 0.0187, -0.0058, 0.001, -7e-05, 0.0),
    10: (-4.0715, -0.0175, 0.0211, -0.0368, 0.0252, -0.01, 0.0024, -0.0003, 2e-05, 0.0),
    11: (-1.1211, 0.0034, -0.0742, 0.0637, -0.0381, 0.0134, -0.0026, 0.0003, -1e-05, 0.0),
    12: (0.0464, -0.092, 0.0339, -0.0168, 0.0044, -0.0005, 1e-05, 3e-06, -2e-07, 0.0),
    13: (-0.795, -0.2987, 0.11, -0.0259, 0.0046, -0.0007, 7e-05, -5e-06, 2e-07, -5e-09),
    14: (-1.3233, -0.199, 0.0846, -0.0285, 0.0073, -0.0013, 0.0002, -1e-05, 5e-07, -9e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.370605, 0.543075, 1.546),  # 1
    (3.837673, 0.151623, None),
    (3.432869, 0.707828, 1.546),
    (-17.0251, 0.022468, None),
    (5.142878, 0.224676, 1.679),  # 5
    (2.533326, 0.588782, None),
    (-1446.17, 0.340433, 1.679),
    (-1446.17, 0.207036, None),
    (3.643447, 0.326355, 1.546),
    (3.822446, 0.317149, None),  # 10
    (3.850899, 0.440632, 1.679),
    (3.049364, 0.177387, None),
    (1.743028, 0.613274, 1.537),
    (1.56, 0.246638, None),
    (0.0, 0.11, 1.5187),  # 15
    (0.0, 0.8098264, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

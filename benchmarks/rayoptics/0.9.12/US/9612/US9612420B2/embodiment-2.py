"""Miniature camera lens, 6 elements, 4.212 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.034254, 0.0053371, 0.017663, -0.041386, -0.011859, 0.095259, -0.073803, 0.0),
    3: (0.0, -0.025127, 0.1443, -0.16655, 0.018052, 0.05289, -0.037466, 0.0),
    4: (-89.339, -0.076628, 0.085102, 0.050746, -0.16719, 0.056498, 0.022167, 0.0),
    5: (-7.3732, -0.015086, 0.0024174, 0.16763, -0.26778, 0.17043, -0.01848, 0.0),
    6: (0.0, -0.0014228, -0.051471, -0.0022146, 0.061843, -0.0043513, -0.0097686, 0.0),
    7: (-14.241, -0.041021, -0.05837, 0.019878, -0.0089884, 0.014296, 0.0020152, 0.0),
    8: (0.0, -0.098116, -0.10081, 0.055904, -0.051849, 0.031942, 0.072341, -0.037625),
    9: (2.4427, -0.10931, -0.028527, 0.028361, 0.035475, -0.0093131, 0.00047973, 0.0010709),
    10: (-5.0427, -0.049546, -0.0025777, 0.10003, -0.051399, -0.0019461, 0.0050424, -0.0012073),
    11: (-0.78304, 0.1293, -0.041565, 0.029985, 0.0098155, -0.0046056, -0.0037856, 0.0012126),
    12: (-24.979, -0.15475, 0.093654, -0.065798, 0.038497, -0.012234, 0.0019044, -0.0001158),
    13: (-8.4275, -0.064113, 0.029272, -0.013648, 0.0044605, -0.00090768, 0.00010173, -4.7341e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.281, None),  # 1
    (1.722, 0.578, 1.535),
    (-8.86, 0.03, None),
    (4.043, 0.25, 1.636),
    (1.603, 0.357, None),  # 5
    (-9.217, 0.41, 1.535),
    (-2.586, 0.139, None),
    (-3.54, 0.25, 1.535),
    (-4.179, 0.293, None),
    (-0.852, 0.322, 1.535),  # 10
    (-1.159, 0.036, None),
    (2.041, 1.116, 1.535),
    (1.836, 0.621, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.572, None),  # 15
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

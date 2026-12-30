"""Miniature camera lens, 7 elements, 1.87 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.092  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (9.7054, -0.0054199, 0.00011027, 1.4261e-05, -6.8889e-07, -3.565e-08),
    2: (-0.2084, 0.0091565, -0.0021396, 0.0032976, -0.00092671, 2.1724e-05),
    3: (-0.1139, -0.0050586, -0.0057481, -0.0060383, 0.0010614, 0.0),
    4: (99.0, -0.012572, -0.017189, -0.0022371, 0.0019264, 0.0),
    5: (87.5501, -0.020381, -0.021096, -0.017564, 0.0041104, 0.0),
    6: (99.0, 0.0079778, -0.011287, -0.016064, -0.0086357, 0.0),
    8: (0.1069, 0.0021498, 0.0032918, -0.0048934, 0.0037284, 0.0),
    9: (2.0534, -0.021155, 0.011055, 0.018651, -0.0018335, 0.0),
    10: (2.7855, -0.015923, 0.0073649, 0.010735, 0.0010233, 0.0),
    11: (-99.0, 0.024082, 0.016938, 0.0014995, 0.0020482, 0.0),
    12: (14.7, -0.012715, -0.0050993, 0.00072678, 0.00075279, 0.0),
    13: (4.9284, -0.022718, 0.00021163, 0.00053046, -0.00047744, 0.0),
    14: (0.3438, -0.03469, 0.0031185, -0.001893, 0.0022183, 0.0),
    15: (23.4751, -0.03595, 0.0061441, -6.3764e-05, -5.0009e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.3574, 0.23, 1.54),  # 1
    (1.4979, 2.4057, None),
    (3.8068, 0.4173, 1.55),
    (-13.5796, 0.2265, None),
    (-9.8386, 0.23, 1.67),  # 5
    (64.9639, 0.0532, None),
    (0.0, 0.03, None),
    (2.2389, 0.6387, 1.55),
    (-2.9651, 0.6314, None),
    (-3.053, 0.23, 1.67),  # 10
    (-8.469, 0.03, None),
    (5.908, 0.6887, 1.54),
    (-3.8343, 0.8435, None),
    (-1.6268, 0.23, 1.67),
    (-9.7519, 0.315, None),  # 15
    (0.0, 0.0, None),
    (0.0, 0.3, None),  # 17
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

"""Miniature camera lens, 9 elements, 2.194 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-23.612, 0.015512, -0.002645, 0.00043566, -5.7835e-05, 5.6573e-06, -3.8061e-07, 1.6686e-08, -4.3149e-10, 5.0485e-12),
    2: (-3.1776, -0.26027, 0.96376, -1.8897, 2.3778, -1.8377, 0.87623, -0.25575, 0.042739, -0.0031887),
    3: (-1.884, -0.33555, 1.3558, -3.5324, 6.1651, -6.7384, 4.6113, -1.9066, 0.42992, -0.040134),
    4: (2.7155, -0.056051, 0.3861, -1.0011, 2.245, -2.8234, 1.8974, -0.52174, 0.0, 0.0),
    5: (-1.0129, -0.0056138, 0.047657, -0.11385, 0.11228, -0.051746, 0.0, 0.0, 0.0, 0.0),
    6: (5.6614, 0.003797, -0.32995, 0.75047, -0.83622, 0.49927, -0.15007, 0.012652, 0.0, 0.0),
    7: (-1.5549, 0.012657, -0.25622, 0.5093, -0.40871, 0.15564, -0.022617, 0.0, 0.0, 0.0),
    8: (3.9993, 0.1091, -0.84316, 1.4209, -1.188, 0.65025, -0.27591, 0.086239, -0.01295, 0.0),
    9: (10.0, 0.18637, -0.84705, 0.70763, 0.14583, -0.52102, 0.28431, -0.059304, 0.0035482, 0.0),
    10: (10.0, -0.31885, 0.79446, -1.3432, 1.206, -0.61266, 0.16668, -0.018453, 0.0, 0.0),
    11: (-10.0, -0.45572, 0.36966, 0.81574, -2.7323, 3.5871, -2.6672, 1.1524, -0.26688, 0.025476),
    12: (2.9372, -0.17526, 0.21975, -0.15207, 0.050286, -0.0021242, -0.0037343, 0.0010866, -9.8464e-05, 0.0),
    13: (10.0, -0.05694, 0.35452, -0.6022, 0.56538, -0.34721, 0.14069, -0.035698, 0.005096, -0.00031133),
    14: (3.4455, -0.077552, 0.0037306, 0.087824, -0.11958, 0.076281, -0.028036, 0.0059956, -0.00068216, 3.1434e-05),
    15: (3.108, 0.10091, -0.13821, 0.092858, -0.043627, 0.013721, -0.0026029, 0.00023333, -7.9094e-07, -8.5379e-07),
    16: (-0.71108, 0.39529, -0.28782, 0.15199, -0.062955, 0.019502, -0.0040971, 0.00053654, -3.9188e-05, 1.2172e-06),
    17: (-0.88081, -0.0061286, -0.040748, 0.014469, -0.0018073, -3.6277e-05, 3.4729e-05, -3.9064e-06, 1.9097e-07, -3.6099e-09),
    18: (-6.9072, 0.031099, -0.038546, 0.014467, -0.0031625, 0.00045373, -4.3577e-05, 2.6697e-06, -9.2612e-08, 1.3614e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.92, 1.403, 1.5444),  # 1
    (1.487, 0.184, None),
    (1.325, 0.551, 1.661),
    (2.67, 0.685, None),
    (3.668, 0.571, 1.5444),  # 5
    (-6.755, 0.05, None),
    (-13.889, 0.576, 1.5444),
    (-3.133, 0.05, None),
    (-18.456, 0.44, 1.5444),
    (-9.419, 0.05, None),  # 10
    (12.687, 0.58, 1.68),
    (6.673, 0.05, None),
    (60.743, 0.392, 1.5444),
    (4.524, 0.293, None),
    (5.437, 0.798, 1.5444),  # 15
    (-1.462, 0.05, None),
    (2.524, 0.589, 1.6032),
    (1.094, 0.8, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.398, None),  # 20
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

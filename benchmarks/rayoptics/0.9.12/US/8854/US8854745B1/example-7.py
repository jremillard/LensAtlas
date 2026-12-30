"""Miniature camera lens, 6 elements, 4.24 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.18799, -0.0028242, 0.00041224, 0.011514, -0.029908, 0.030094, -0.010752, 0.0),
    3: (-20.0, 0.01367, 0.017946, -0.026215, 0.030295, -0.026347, 0.0060684, 0.0),
    4: (-20.0, -0.043971, 0.11583, -0.14482, 0.12699, -0.084755, 0.022368, 0.0),
    5: (-4.0105, -0.01049, 0.090113, -0.060696, 0.036166, -0.024152, 0.0097784, 0.0),
    7: (3.0, -0.059274, 0.047863, -0.084196, 0.093969, -0.057412, 0.017309, 0.0),
    8: (2.2404, -0.07731, 0.02066, -0.078424, 0.060698, -0.035529, 0.0094313, 0.0),
    9: (-1.0, -0.083807, 0.01349, -0.05014, -0.014518, 0.027016, -0.0097931, 0.0020186),
    10: (-10.742, -0.10834, 0.0097574, 0.049744, -0.057095, 0.032623, -0.0083539, 0.00087125),
    11: (-2.9847, 0.17139, -0.2966, 0.35841, -0.22397, 0.067967, -0.0082808, 0.00010352),
    12: (-3.1696, 0.15589, -0.19761, 0.17837, -0.09756, 0.030814, -0.0051144, 0.00033998),
    13: (-19.957, -0.059669, -0.051318, 0.049305, -0.019383, 0.0045306, -0.00059342, 3.2672e-05),
    14: (-7.7137, -0.037079, 0.0034803, 0.0012149, -0.0006783, 0.00013949, -1.4353e-05, 6.1705e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.359, None),  # 1
    (1.839, 0.626, 1.544),
    (-95.809, 0.043, None),
    (3.701, 0.25, 1.639),
    (1.727, 0.32, None),  # 5
    (0.0, 0.054, None),
    (7.29, 0.547, 1.514),
    (9.868, 0.229, None),
    (14.286, 0.454, 1.514),
    (-2.107, 0.198, None),  # 10
    (-1.083, 0.31, 1.607),
    (-1.195, 0.403, None),
    (-80.092, 0.764, 1.514),
    (1.76, 0.5, None),
    (0.0, 0.4, 1.517),  # 15
    (0.0, 0.199, None),  # 16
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

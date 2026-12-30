"""Miniature camera lens, 7 elements, 3.538 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-8.1481, 0.084136, 0.096923, -0.88983, 1.9458, -2.0295, 0.46061, 0.40858),
    2: (3.4017, 0.0035906, -1.8014, 4.3984, -9.2609, 14.924, -8.6745, -1.6821),
    3: (1.6865, 0.058919, -1.1467, 1.8065, -5.3131, 13.624, -8.918, -3.0127),
    4: (0.0, -0.05447, -0.14514, -1.0987, 0.6075, 3.2263, -1.3822, -3.3758),
    5: (-0.13346, 0.023315, -0.32254, 1.4625, -5.3478, 6.3491, 5.2843, -11.117),
    6: (1.3324, -0.020969, 0.11109, 0.018401, 0.085485, -0.087043, -0.19067, 0.23173),
    7: (8.5432, -0.097127, 0.14496, -0.15792, 0.1054, -0.049247, 0.0046978, 0.0040737),
    8: (0.0, -0.056997, 0.056169, -0.0065812, 0.0036333, 0.011934, -0.004869, 0.00023033),
    9: (-0.47425, -0.030929, -0.0075018, -0.0052211, 0.033535, -0.0010241, 0.0026584, -0.002125),
    10: (-5.1423, -0.1901, 0.1386, -0.040173, 0.012286, -0.00026567, 0.00014257, 0.00013609),
    11: (1.3683, -0.22221, -0.059822, 0.0, 0.013832, -0.002826, 0.00060501, 0.00045159),
    12: (1.9472, 0.026048, -0.21714, 0.18512, -0.084048, 0.021916, -0.0030131, 0.00014906),
    13: (-4.1475, -0.2711, 0.1528, -0.038898, 0.0018436, 0.0012275, -0.00024684, 1.3467e-05),
    14: (-3.533, -0.21082, 0.12115, -0.047963, 0.012147, -0.0018788, 0.00015978, -5.7248e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.922, 0.615, 1.5445),  # 1
    (3.334, 0.056, None),
    (2.964, 0.276, 1.8052),
    (12.639, 0.227, None),
    (-1.204, 0.21, 1.6713),  # 5
    (-2.796, 0.025, None),
    (3.905, 0.348, 1.755),
    (-16.133, 0.227, None),
    (-2.899, 0.214, 1.5445),
    (-5.758, 0.03, None),  # 10
    (2.168, 0.378, 1.5445),
    (3.171, 0.258, None),
    (1.412, 0.386, 1.5352),
    (1.134, 1.017, None),
    (0.0, 0.21, 1.5163),  # 15
    (0.0, 0.1, None),  # 16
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

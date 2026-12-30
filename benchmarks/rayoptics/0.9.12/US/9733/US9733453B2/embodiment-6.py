"""Miniature camera lens, 6 elements, 4.96 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.13178, 0.0019976, 0.001197, -0.0023814, 0.00045295, 0.00037042, -0.00028191, 0.0),
    2: (-30.0, -0.0039903, 0.011594, -0.018666, 0.017439, -0.0091321, 0.0018818, 0.0),
    4: (2.7885, -0.078085, 0.045122, -0.019062, -0.0048633, 0.016287, -0.0075118, 0.0),
    5: (-4.2812, 0.013621, 0.0087693, 0.013198, -0.019415, 0.015726, -0.0020368, 0.0),
    6: (-30.0, -0.036605, -0.0091585, 0.03491, -0.042167, 0.025755, 0.0, 0.0),
    7: (3.0, -0.065302, 0.013803, -0.0020024, 0.00068109, 0.0045403, 0.0, 0.0),
    8: (3.0, -0.051424, -0.0077752, -0.0010724, -0.00037094, -0.00019258, 0.0012504, -0.00041406),
    9: (-1.0, 0.0010582, -0.018216, 0.00086852, 0.0015993, -0.00076727, 0.00010091, 0.0),
    10: (-7.0246, -0.031688, -0.015626, 0.016227, -0.0038885, 3.2471e-05, 9.0588e-05, -6.2844e-06),
    11: (-0.45586, 0.049501, -0.018563, 0.0057093, 0.0013704, -0.00019421, -0.00012685, 2.0624e-05),
    12: (-7.0986, -0.090946, 0.035626, -0.013815, 0.003749, -0.00065823, 7.008e-05, -3.3853e-06),
    13: (-4.8321, -0.048811, 0.013595, -0.0033652, 0.00051738, -5.1433e-05, 3.0162e-06, -7.6161e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.977, 0.798, 1.544),  # 1
    (210.602, 0.103, None),
    (0.0, -0.053, None),
    (3.521, 0.24, 1.65),
    (1.831, 0.368, None),  # 5
    (76.853, 0.354, 1.639),
    (24.745, 0.335, None),
    (5.468, 0.602, 1.544),
    (-1331.867, 0.5, None),
    (-1.216, 0.349, 1.544),  # 10
    (-1.638, 0.133, None),
    (1.457, 0.75, 1.535),
    (1.386, 0.6, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.707, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))

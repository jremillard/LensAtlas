"""Miniature camera lens, 5 elements, 3.543 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.028418, -0.0093075, 0.070391, -0.20044, 0.34988, -0.38485, 0.25512, -0.085426),
    2: (-49.446, -5.9279e-05, -0.15598, 0.653, -1.3708, 1.648, -1.0832, 0.29039),
    3: (99.288, 0.0045512, 0.11752, -0.027005, -0.061132, 0.076061, -0.011166, -0.011757),
    4: (51.117, 0.0069188, 0.66168, -3.1897, 9.8187, -17.039, 15.564, -5.8299),
    5: (89.709, -0.19973, 0.32728, -1.7652, 5.5267, -10.149, 9.8172, -3.778),
    6: (60.515, -0.14956, -0.016739, 0.15041, -0.38833, 0.44047, -0.17819, 0.016049),
    7: (6.0609, -0.076356, 0.071409, -0.074962, 0.060451, -0.023894, 0.0043797, -0.00028406),
    8: (-0.84424, 0.14337, -0.13785, 0.10556, -0.043144, 0.010729, -0.0015337, 8.658e-05),
    9: (-10.419, -0.075177, 0.027208, -0.0032658, 0.00024382, -5.5456e-05, 9.4071e-06, -5.2606e-07),
    10: (-10.917, -0.05937, 0.023386, -0.0079779, 0.0017609, -0.00024028, 1.8795e-05, -6.332e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.393, 0.591, 1.5441),  # 1
    (5.278, 0.088, None),
    (56.216, 0.145, 1.847),
    (7.694, 0.439, None),
    (-8.502, 0.162, 2.024),  # 5
    (-10.006, 0.27, None),
    (-5.209, 0.927, 1.5441),
    (-1.055, 0.409, None),
    (-3.414, 0.368, 1.5352),
    (1.694, 0.344, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.526, None),  # 12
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))

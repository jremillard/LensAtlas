"""Wide-angle lens, 4 elements, 2.33 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.13811, 0.053226, 0.59767, -0.87037, 0.017958, 4.6638, 0.0, 0.0),
    2: (-3.356, 0.27159, -1.0941, 7.4633, -16.055, 8.4728, 0.0, 0.0),
    4: (3.0062, -0.22874, -0.13919, -1.0153, 6.2843, -22.508, 0.0, 0.0),
    5: (6.7394, -0.11344, 0.056693, -0.2277, 1.968, -7.4476, 7.1444, 0.0),
    6: (9.5125, -0.084583, -0.062586, 0.40153, -0.037154, -0.27143, 0.1771, 0.0),
    7: (-1.0036, 0.17193, -0.3413, 0.24412, -0.17821, 0.33867, 0.025605, -0.13997),
    8: (-82.571, 0.0079393, -0.15692, 0.20693, -0.14714, 0.059182, -0.012077, 0.00095024),
    9: (-9.0403, -0.05772, 0.027466, -0.032114, 0.025975, -0.011824, 0.0027324, -0.00024636),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.147, 0.318, 1.544),  # 1
    (2.199, 0.1, None),
    (0.0, 0.139, None),
    (-2.347, 0.2, 1.66),
    (-2.626, 0.299, None),  # 5
    (-3.182, 0.526, 1.544),
    (-0.815, 0.1, None),
    (2.635, 0.276, 1.607),
    (1.064, 0.369, None),
    (0.0, 0.21, 1.517),  # 10
    (0.0, 0.821, None),  # 11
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
print(json.dumps(out))

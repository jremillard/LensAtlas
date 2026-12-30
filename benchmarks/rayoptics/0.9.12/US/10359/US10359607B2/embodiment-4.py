"""Wide-angle lens, 5 elements, 1.82 mm, f/2.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-56.078, 0.16901, -0.10699, 0.059071, -0.021023, 0.0040634, -0.00042112, 0.0),
    2: (20.401, 0.62911, -1.2289, 5.5657, -15.697, 25.3, -15.607, 0.0),
    4: (15.157, -0.039526, -0.096677, 0.074654, -3.1159, 5.9623, 0.0, 0.0),
    5: (-1.4206, 0.0025753, 0.13901, -0.3227, -0.19345, 0.25777, 0.0, 0.0),
    7: (-6.9364, -0.41062, 0.68298, -0.86139, 0.54879, -0.29832, 0.027637, 0.0),
    8: (-2.0378, -0.41928, 0.58782, -0.46498, 0.13963, 0.017798, -0.01419, 0.0),
    9: (0.90658, 0.32165, -0.1993, -0.0044346, 0.38521, -0.48022, 0.24004, -0.044215),
    10: (-1.0857, 0.099196, -0.02663, 0.066821, -0.074796, 0.072962, -0.034654, 0.0056111),
    11: (-7.9084, -0.26324, 0.11566, -0.030701, -0.0068566, 0.0086504, -0.0023082, 0.00019964),
    12: (-4.0507, -0.2067, 0.13903, -0.068257, 0.021889, -0.0043604, 0.00048222, -2.2272e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.229, 0.516, 1.545),  # 1
    (5.016, 0.518, None),
    (0.0, -0.009, None),
    (2.97, 1.083, 1.545),
    (-0.941, -0.278, None),  # 5
    (0.0, 0.308, None),
    (2.425, 0.25, 1.66),
    (1.199, 0.325, None),
    (-2.053, 0.68, 1.545),
    (-1.011, 0.398, None),  # 10
    (1.381, 0.32, 1.66),
    (0.8, 0.5, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.274, None),  # 14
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
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))

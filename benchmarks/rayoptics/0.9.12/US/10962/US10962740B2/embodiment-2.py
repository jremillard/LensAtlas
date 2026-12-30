"""Miniature camera lens, 7 elements, 3.96 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.702, -0.019098, 0.024496, -0.075638, 0.092931, -0.0705, 0.02766, -0.0054164, 0.0),
    2: (-9.3631, -0.10938, 0.041319, 0.07316, -0.13944, 0.10001, -0.035512, 0.0050726, 0.0),
    3: (-29.8045, 0.035919, -0.2945, 0.61164, -0.67966, 0.44764, -0.15826, 0.023811, 0.0),
    4: (2.4824, -0.074012, -0.070898, 0.25417, -0.40903, 0.41704, -0.24472, 0.066129, 0.0),
    5: (84.5937, -0.047586, 0.035993, -0.23525, 0.46104, -0.55206, 0.34829, -0.091523, 0.0),
    6: (1.6538, -0.074567, -0.070245, 0.11458, -0.27722, 0.29055, -0.12886, 0.018686, 0.0),
    7: (1.0657, 0.11963, -0.30632, 0.59791, -0.91525, 0.92176, -0.49155, 0.11072, 0.0),
    8: (2.0521, 0.027976, -0.029331, 0.082704, -0.17885, 0.18732, -0.093159, 0.018586, 0.0),
    9: (1.7826, -0.19925, 0.21327, -0.20825, 0.13637, -0.067285, 0.020025, -0.0024331, 0.0),
    10: (2.0694, -0.12107, 0.0088515, 0.03945, -0.03673, 0.010316, -0.00012342, -0.00020794, 0.0),
    11: (-9.6073, 0.089983, -0.054797, -0.017392, 0.0362, -0.02723, 0.0086006, -0.00093293, 0.0),
    12: (-7.7528, 0.088409, 0.00030816, -0.010087, -0.013105, 0.0089417, -0.0018854, 0.00013462, 0.0),
    13: (99.0, -0.17347, 0.095842, -0.047799, 0.020456, -0.0054921, 0.00084579, -6.9049e-05, 2.3259e-06),
    14: (-6.7763, -0.11733, 0.066758, -0.028858, 0.0084404, -0.0016035, 0.00018731, -1.2006e-05, 3.1876e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8425, 0.6592, 1.55),  # 1
    (3.8868, 0.0615, None),
    (2.6652, 0.24, 1.73),
    (2.4973, 0.3376, None),
    (13.6954, 0.4452, 1.55),  # 5
    (-10.6887, 0.1922, None),
    (-1.797, 0.24, 1.74),
    (-2.8549, 0.02, None),
    (2.9269, 0.3587, 1.7),
    (3.7705, 0.3352, None),  # 10
    (15.5356, 0.5114, 1.59),
    (-1.6482, 0.3216, None),
    (-49.1743, 0.32, 1.54),
    (1.2172, 0.8438, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.0536, None),
    (0.0, -0.044219, None),  # 17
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))

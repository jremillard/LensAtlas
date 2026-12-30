"""Wide-angle lens, 5 elements, 2.95 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.5058, -0.038537, 0.77621, -7.6557, 45.775, -171.48, 405.26, -587.42, 477.04, -166.87),
    3: (-65.0624, 0.20655, -0.60241, 1.8245, -3.2881, -7.9348, 57.717, -134.36, 143.07, -59.557),
    4: (37.8606, -0.20145, -0.38101, 2.4418, -8.6972, 4.1258, 54.16, -169.35, 208.18, -98.514),
    5: (-73.6438, 0.065206, -2.4146, 12.33, -36.24, 66.012, -73.372, 46.976, -15.042, 1.6153),
    6: (31.1354, 0.21023, -2.8335, 12.879, -35.216, 61.533, -68.228, 46.378, -17.635, 2.8749),
    7: (0.6588, 0.055594, -0.50529, 0.083808, 1.1961, -1.9002, 1.2053, -0.27552, 0.0, 0.0),
    8: (9.3974, 0.16996, -0.25469, -1.0662, 3.1369, -3.5785, 2.2178, -0.77615, 0.13892, -0.0089261),
    9: (-3.794, 0.011782, 0.090532, -0.68732, 1.2488, -1.0066, 0.43294, -0.10308, 0.012689, -0.0006162),
    10: (-0.0708, 0.24183, -0.92337, 1.6564, -1.7256, 1.1092, -0.44017, 0.10513, -0.0139, 0.00078528),
    11: (-2.4987, -0.28536, 0.25669, -0.16224, 0.07134, -0.022076, 0.0047276, -0.00066469, 5.4803e-05, -1.9933e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1513, None),  # 1
    (1.4025, 0.4003, 1.55),
    (3.4981, 0.3697, None),
    (-5.8792, 0.24, 1.67),
    (11.5369, 0.03, None),  # 5
    (10.905, 0.7104, 1.55),
    (-2.626, 0.1853, None),
    (-4.5436, 0.4736, 1.55),
    (-0.9572, 0.3812, None),
    (-1.813, 0.3598, 1.55),  # 10
    (1.4324, 0.3879, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3534, None),  # 13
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))

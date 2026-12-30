"""Wide-angle lens, 7 elements, 2.869 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (71.081, 0.0055394, -0.00077793, 0.00011371, -1.266e-05, 9.787e-07, -5.0332e-08, 1.6449e-09, -3.1121e-11, 2.6723e-13),
    5: (0.43014, 0.0061227, 0.00018796, -0.00067359, 0.00033172, -8.7403e-05, 1.3821e-05, -1.3134e-06, 6.923e-08, -1.5602e-09),
    6: (33.832, -0.0017573, -0.00056818, 0.00028022, -9.3201e-05, 1.8451e-05, -2.2261e-06, 1.5581e-07, -5.4786e-09, 6.5689e-11),
    7: (-14.122, -0.0047562, 0.00032965, 3.0664e-05, -3.4858e-05, 1.2544e-05, -2.5449e-06, 3.0139e-07, -1.931e-08, 5.1572e-10),
    10: (-283.19, -0.0018656, 0.00029801, -0.0004069, 0.00021786, -6.7539e-05, 1.2812e-05, -1.4639e-06, 9.2461e-08, -2.4765e-09),
    11: (12.576, -0.016444, 0.00429, -0.00046376, -0.00019828, 9.0109e-05, -1.7219e-05, 1.8131e-06, -1.0205e-07, 2.382e-09),
    12: (12.576, -0.016444, 0.00429, -0.00046376, -0.00019828, 9.0109e-05, -1.7219e-05, 1.8131e-06, -1.0205e-07, 2.382e-09),
    13: (-6.7118, -0.0057913, 0.0021312, -0.00058803, 0.00010598, -1.3018e-05, 1.0669e-06, -5.5242e-08, 1.6154e-09, -2.0126e-11),
    14: (-3.3635, -0.0043202, 0.0012797, -0.00023808, 3.3336e-05, -3.4403e-06, 2.4804e-07, -1.1729e-08, 3.2457e-10, -3.9755e-12),
    15: (-106.92, -0.0066855, 0.0016352, -0.00030086, 4.2204e-05, -4.1115e-06, 2.6788e-07, -1.1186e-08, 2.7032e-10, -2.8668e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -12.445, None),  # 1
    (18.716, 1.1, 1.7725),
    (4.69, 2.255, None),
    (38.532, 0.916, 1.5365),
    (4.503, 2.185, None),  # 5
    (-21.592, 5.018, 1.6604),
    (-7.728, 1.241, None),
    (13.793, 2.576, 1.497),
    (-5.578, 0.1, None),
    (25.492, 2.328, 1.5365),  # 10
    (-18.929, 0.0, None),
    (-18.929, 0.879, 1.6604),
    (4.273, 0.627, None),
    (4.034, 3.831, 1.5365),
    (-11.793, 0.512, None),  # 15
    (0.0, 0.9, 1.5168),
    (0.0, 2.984, None),  # 17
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))

"""Camera lens, 5 elements, 10.58 mm, f/2.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2034, -0.0010598, -0.00048789, 0.00018785, -2.9895e-05, 2.1494e-05, -7.1572e-06, 1.134e-06),
    2: (1.079, -0.00057556, -0.012216, 0.0042673, 0.001314, -0.0008941, 8.8556e-05, 1.3786e-05),
    4: (-84.1342, 0.014271, -0.044193, 0.042263, -0.018582, 0.0038377, -0.00032878, 1.1827e-06),
    5: (-12.0913, 0.027446, -0.046342, 0.051172, -0.026083, 0.0066358, -0.00086532, 4.6228e-05),
    6: (-5.2105, 0.0096073, -0.010274, 0.0072818, -0.0022513, 0.00047795, -5.8269e-05, 3.1397e-06),
    7: (99.0, -0.013406, -0.0034463, 0.003255, -0.00060148, 7.1444e-05, 1.2569e-05, -2.6437e-07),
    8: (-99.0, 0.01693, 0.002951, -0.0020922, 0.00039233, -1.3661e-05, 2.4798e-05, -7.9001e-06),
    9: (99.0, 0.014943, 0.015614, -0.0076088, 0.0017442, -0.0003925, 0.00015175, -2.5302e-05),
    10: (99.0, -0.15447, 0.08394, -0.031478, 0.0042029, 0.0023674, -0.0011252, 0.00015261),
    11: (-10.5677, -0.12779, 0.08848, -0.048767, 0.020064, -0.0054647, 0.00087618, -6.1886e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8504, 1.3, 1.55),  # 1
    (3.674, 0.3662, None),
    (0.0, 0.006, None),
    (22.9126, 0.3, 1.65),
    (3.8586, 0.7094, None),  # 5
    (2.7523, 1.2942, 1.55),
    (-29.4584, 0.6646, None),
    (300.0, 0.8107, 1.65),
    (-24.2857, 0.8148, None),
    (-126.216, 0.4126, 1.55),  # 10
    (4.0739, 1.1398, None),
    (0.0, 0.3, 1.52),
    (0.0, 3.0005, None),  # 13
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
print(json.dumps(out))

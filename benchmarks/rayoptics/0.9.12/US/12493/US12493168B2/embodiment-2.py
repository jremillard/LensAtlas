"""Wide-angle lens, 7 elements, 1.87 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.094  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.0, 0.008896625, -0.001267926, 0.0001132222, -6.21596e-06, 2.163596e-07, -4.685529e-09, 5.759366e-11, -3.05661e-13, 0.0),
    4: (0.0, 0.006865797, -0.0007123802, -6.806527e-05, 2.001524e-05, -1.719369e-06, 7.177252e-08, -1.239284e-09, 0.0, 0.0),
    6: (0.0, -0.003931661, 0.0003003826, -0.0001164083, 1.518822e-05, -7.862445e-07, 1.723944e-09, 1.28916e-09, -3.401103e-11, 0.0),
    7: (6.7085, -0.001781031, 0.0001727944, -6.218895e-05, 1.366894e-05, -1.594372e-06, 1.06047e-07, -3.804826e-09, 5.81309e-11, 0.0),
    11: (-3.05207, 0.003948954, -0.0008220145, -4.81149e-06, -3.807537e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (10.7387, -0.0008517317, 0.003307983, -0.001225497, 0.0002759358, -1.349028e-05, 0.0, 0.0, 0.0, 0.0),
    13: (-13.7044, -0.02694057, 0.004087835, -0.0008016566, 1.499669e-05, 0.0001377305, -3.905487e-05, 3.146206e-06, 0.0, 0.0),
    14: (0.0, -0.04126876, 0.004945868, -0.001505675, -0.0001952128, 0.0003271479, -0.0001532366, 3.816157e-05, -5.046356e-06, 2.646362e-07),
    15: (0.0, -0.0013437, 0.005165368, -0.002685407, 0.001047833, -0.0003720455, 9.439707e-05, -1.422494e-05, 9.101918e-07, 0.0),
    16: (0.0, -0.04253913, 0.02205385, -0.008359362, 0.002943962, -0.0007574378, 0.000131909, -1.55804e-05, 9.330806e-07, 0.0),
    18: (0.0, -0.05395678, 0.01244443, -0.005833802, 0.002904706, -0.001081639, 0.0002523581, -3.368902e-05, 1.937858e-06, 0.0),
    19: (0.0, -0.02701645, -0.0007180095, 0.001654291, -0.000643505, 0.0001494689, -2.344785e-05, 2.366525e-06, -1.36654e-07, 3.395892e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (21.1257, 1.0, 1.804),  # 1
    (5.9355, 4.646, None),
    (-9.7465, 0.7, 1.544),
    (6.9299, 1.6, None),
    (0.0, 0.548, None),  # 5
    (18.5625, 3.0, 1.639),
    (-11.8296, 0.1, None),
    (0.0, 7.05, 1.804),
    (0.0, 0.263, None),
    (0.0, -0.163, None),  # 10
    (4.6127, 0.901, 1.544),
    (-6.9144, 0.2, None),
    (8.118, 1.071, 1.66),
    (2.3044, 0.3, None),
    (4.6119, 1.3, 1.544),  # 15
    (-9.808, 0.2, None),
    (0.0, 0.39, None),
    (3.2636, 1.4, 1.639),
    (3.1417, 0.5, None),
    (0.0, 0.3, 1.517),  # 20
    (0.0, 1.21, None),  # 21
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
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
print(json.dumps(out))

"""Wide-angle lens, 6 elements, 1.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.093  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-99.99, 0.0019266, -1.2032e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.2304, -0.00038757, -0.0055188, -0.0019354, 0.0033592, -0.0013545, 0.00027579, -2.2796e-05),
    3: (-1.2226, 0.021661, -0.019365, 0.0029018, 0.0, 0.0, 0.0, 0.0),
    4: (-0.0924, 0.081592, -0.13541, 0.68303, -1.7186, 2.5184, -2.0078, 0.69115),
    6: (-98.4665, 0.033871, -0.38519, 2.0322, -5.9396, 9.8211, -8.5758, 3.0717),
    7: (2.2131, -0.097708, 0.09707, -0.093418, 0.056717, -0.013693, -0.0021874, 0.0013395),
    8: (-9.3447, -0.016312, 0.0034585, 5.6847e-05, -0.0011692, 0.0009647, -0.00027375, 2.5609e-05),
    9: (-31.2996, 0.022347, -0.056048, 0.044133, -0.021924, 0.0069003, -0.0011826, 8.2298e-05),
    10: (-56.1254, 0.055178, -0.070779, 0.040918, -0.01412, 0.0031226, -0.00042228, 2.5887e-05),
    11: (2.821, -0.019066, 0.013607, -0.010054, 0.0065827, -0.0020971, 0.0003116, -1.7661e-05),
    12: (-5.3292, -0.0095164, -0.0049435, 0.0032227, -0.00081158, 0.00010696, -7.1475e-06, 1.9116e-07),
    13: (-0.094, -0.046205, 0.008483, -0.0013074, 0.0001065, -3.6526e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-80.0, 1.1097, 1.53),  # 1
    (1.7539, 0.7675, None),
    (1.835, 0.4762, 1.62),
    (1.3938, 0.7943, None),
    (0.0, 0.0781, None),  # 5
    (13.9724, 1.1808, 1.53),
    (-2.7711, 0.4156, None),
    (2.2687, 0.6364, 1.53),
    (4.8886, 0.4677, None),
    (-5.4372, 0.6842, 1.53),  # 10
    (-4.8553, 0.3386, None),
    (1.8325, 1.45, 1.53),
    (3.1187, 0.5905, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.7911, None),  # 15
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
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
print(json.dumps(out))

"""Wide-angle lens, 7 elements, 1.468 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.073  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    4: (-0.9028, -0.050001, 0.0086747, -0.082771, 0.070835, -0.033327, 0.011412, -0.003096, 0.00063965, -9.1482e-05, 7.9259e-06, -2.9932e-07, -5.7538e-09, 6.3814e-10, 4.8461e-12),
    5: (-5.3717, 1.4977, -4.5353, 12.391, -27.171, 44.493, -53.657, 47.652, -31.149, 14.888, -5.116, 1.2239, -0.19207, 0.017591, -0.00070092),
    6: (6.3042, 0.03967, 0.31148, -1.7855, 7.1301, -19.367, 37.202, -51.528, 51.914, -37.998, 19.96, -7.3191, 1.776, -0.25587, 0.016545),
    7: (43.134, 0.085078, -0.093124, 0.53911, -0.79077, -2.031, 12.646, -28.316, 35.383, -25.904, 10.404, -1.7717, 6.4963e-05, 0.00014246, 3.5856e-05),
    10: (-3.3371, 0.0052817, -0.0052037, 0.004425, -0.0024759, 0.00077914, -9.1729e-05, -1.7307e-05, 6.0499e-06, -4.8687e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-163.55, -0.18373, 0.011619, 0.12178, -0.1087, 0.046789, -0.011543, 0.0016396, -0.00012204, 3.5479e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-66.215, -0.20435, 0.063557, 0.075845, -0.085393, 0.039655, -0.010342, 0.0015659, -0.00012738, 4.2486e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-22.093, -0.081067, 0.093472, -0.063765, 0.03085, -0.010355, 0.0022913, -0.00031575, 2.4464e-05, -8.1266e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-5.9602, -0.0040485, 0.013198, -0.010005, 0.0041426, -0.0010777, 0.00018747, -2.1499e-05, 1.4512e-06, -4.2766e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-14.458, 0.03205, -0.01042, 0.0073882, -0.0047955, 0.0017242, -0.00034265, 3.7943e-05, -2.1987e-06, 5.2148e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -4.716, None),  # 1
    (8.324, 1.175, 2.0509),
    (2.731, 1.048, None),
    (0.992, 0.405, 1.5346),
    (0.635, 0.946, None),  # 5
    (4.037, 0.625, 1.6613),
    (7.301, 0.752, None),
    (-18.314, 1.736, 1.5928),
    (-2.008, 0.05, None),
    (4.0, 1.926, 1.5444),  # 10
    (-4.26, 0.03, None),
    (-4.993, 0.741, 1.661),
    (2.776, 0.421, None),
    (1.724, 1.37, 1.5444),
    (-15.67, 0.389, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.504, None),  # 17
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

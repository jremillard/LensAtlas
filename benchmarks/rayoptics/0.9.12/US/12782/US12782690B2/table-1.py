"""Wide-angle lens, 7 elements, 1.453 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.073  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    4: (-0.89513, -0.046639, 0.0090672, -0.082764, 0.070828, -0.033328, 0.011412, -0.003096, 0.00063966, -9.1478e-05, 7.9268e-06, -2.9919e-07, -5.7482e-09, 6.2854e-10, 0.0),
    5: (-4.4076, 1.5031, -4.5345, 12.392, -27.171, 44.493, -53.657, 47.652, -31.149, 14.888, -5.116, 1.2239, -0.19207, 0.017591, -0.00070092),
    6: (5.0035, 0.031459, 0.3096, -1.7884, 7.1285, -19.368, 37.201, -51.528, 51.914, -37.998, 19.96, -7.3191, 1.776, -0.25587, 0.016545),
    7: (41.729, 0.08638, -0.095851, 0.53221, -0.79765, -2.0363, 12.643, -28.318, 35.382, -25.905, 10.404, -1.7719, 0.0, 0.0, 0.0),
    10: (-2.8324, 0.0058153, -0.0051035, 0.0044242, -0.0024718, 0.0007798, -9.1532e-05, -1.7268e-05, 6.059e-06, -4.8493e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-88.275, -0.18273, 0.011683, 0.12179, -0.1087, 0.04679, -0.011543, 0.0016396, -0.00012204, 3.5479e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-68.59, -0.2046, 0.063605, 0.075844, -0.085393, 0.039655, -0.010342, 0.0015659, -0.00012738, 4.2486e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-26.82, -0.080257, 0.093466, -0.063761, 0.030851, -0.010354, 0.0022913, -0.00031575, 2.4464e-05, -8.1247e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-6.5675, -0.0037442, 0.013246, -0.01001, 0.0041406, -0.001078, 0.00018744, -2.1502e-05, 1.4509e-06, -4.2554e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-23.323, 0.030671, -0.01093, 0.0073475, -0.0047954, 0.0017247, -0.00034262, 3.7944e-05, -2.1991e-06, 5.2035e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -4.322, None),  # 1
    (8.4, 0.6, 1.8707),
    (2.713, 1.077, None),
    (0.972, 0.418, 1.5346),
    (0.637, 0.933, None),  # 5
    (4.26, 0.789, 1.6613),
    (7.897, 0.795, None),
    (-17.813, 1.631, 1.5928),
    (-2.0, 0.05, None),
    (3.901, 1.87, 1.5444),  # 10
    (-4.323, 0.03, None),
    (-4.976, 0.569, 1.661),
    (2.814, 0.313, None),
    (1.695, 1.337, 1.5444),
    (-18.197, 0.375, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.501, None),  # 17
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

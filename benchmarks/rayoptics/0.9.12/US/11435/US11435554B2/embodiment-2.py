"""Miniature camera lens, 5 elements, 7.15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.3269, 0.003622, 0.013007, -0.02142, 0.024524, -0.01589, 0.005652, -0.00088, 3.9617e-06, 5.62e-06),
    2: (-53.9462, 0.011703, 0.057752, -0.10738, 0.020698, 0.10215, -0.11597, 0.056443, -0.013417, 0.001274),
    3: (-43.3374, 0.006142, 0.055697, -0.06421, -0.11146, 0.31124, -0.29871, 0.14647, -0.036878, 0.0038),
    4: (-53.3488, 0.13852, -0.35074, 1.3582, -3.6324, 6.1801, -6.5944, 4.2957, -1.5636, 0.24409),
    6: (99.0, -0.06368, 0.032919, -0.21809, 0.2874, -0.24158, 0.10644, -0.01715, 0.0, 0.0),
    7: (12.1536, -0.04178, -0.02662, -0.0521, 0.062561, -0.027426, -0.00326, 0.005512, 0.0, 0.0),
    8: (-69.6135, -0.0262, 0.037653, 0.041712, -0.05383, 0.021067, -0.00353, 0.000217, 0.0, 0.0),
    9: (99.0, 0.063994, -0.01755, 0.10275, -0.09994, 0.043486, -0.00981, 0.000893, 0.0, 0.0),
    10: (1.5282, -0.18666, 0.08186, -0.04328, 0.014386, -0.0020349, 7.31e-05, 3.89e-06, 0.0, 0.0),
    11: (132.4224, -0.18607, 0.097703, -0.06355, 0.031214, -0.010118, 0.001792, -0.00013, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8514, 1.2808, 1.55),  # 1
    (-3.5975, 0.0548, None),
    (-3.0857, 0.3105, 1.65),
    (4.681, 0.2647, None),
    (0.0, 0.2938, None),  # 5
    (13.0405, 0.2691, 1.67),
    (-12.7363, 0.3106, None),
    (-5.1163, 0.26, 1.55),
    (20.4982, 1.6582, None),
    (-4.9417, 0.272, 1.55),  # 10
    (-18.8159, 0.6096, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.606, None),  # 13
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
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))

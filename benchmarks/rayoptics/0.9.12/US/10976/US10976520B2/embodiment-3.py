"""Miniature camera lens, 8 elements, 3.94 mm, f/1.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-24.8345, 0.019336, -0.031201, -0.057429, 0.22347, -0.30713, 0.23366, -0.10348, 0.024928, -0.002522),
    2: (-37.2277, 0.05111, -0.20614, 0.2943, -0.11557, -0.1991, 0.32604, -0.2116, 0.067069, -0.0085181),
    3: (-14.6476, 0.25482, -0.58544, 0.94425, -1.0354, 0.71106, -0.30112, 0.076522, -0.010707, 0.0006343),
    4: (-18.0807, 0.046132, -0.27631, 0.38108, -0.42231, 0.37294, -0.2097, 0.068344, -0.011824, 0.00084223),
    5: (-16.5339, 0.013104, -0.15971, 0.20283, -0.26928, 0.37272, -0.28112, 0.10231, -0.015845, 0.00059333),
    6: (81.7327, -0.1076, 0.31023, -0.82753, 1.237, -1.0665, 0.54288, -0.16079, 0.025606, -0.0016956),
    7: (41.8299, -0.088603, 0.25218, -0.50298, 0.26932, 0.49109, -0.94198, 0.67995, -0.23311, 0.031346),
    8: (-14.9439, 0.062704, -0.014998, 0.023099, -0.19239, 0.35441, -0.27665, 0.094312, -0.0054135, -0.0025824),
    9: (-99.0, -0.063786, 0.071626, -0.15292, 0.30005, -0.38564, 0.29633, -0.12951, 0.029555, -0.0027309),
    10: (4.6782, -0.084667, -0.015971, 0.068408, -0.13859, 0.18547, -0.15179, 0.072673, -0.018284, 0.0018506),
    11: (-26.5711, 0.013497, 0.067121, -0.23444, 0.30644, -0.26963, 0.15868, -0.05952, 0.0127, -0.0011524),
    12: (-99.0, 0.062265, -0.061782, 0.016058, -0.019614, 0.016635, -0.0062776, 0.0011978, -0.00011428, 4.3507e-06),
    13: (-27.9773, 0.19647, -0.40935, 0.44367, -0.38332, 0.22279, -0.080874, 0.017735, -0.0021599, 0.00011239),
    14: (-68.3969, 0.075709, -0.089808, 0.009801, 0.016184, -0.0090853, 0.0023341, -0.00033129, 2.4963e-05, -7.7861e-07),
    15: (-6.9808, -0.20415, 0.044857, 0.013165, -0.0085048, 0.0018974, -0.00022196, 1.3641e-05, -3.5795e-07, 9.1772e-10),
    16: (-3.4225, -0.16916, 0.087763, -0.033253, 0.0092151, -0.001794, 0.00023248, -1.8754e-05, 8.4109e-07, -1.5873e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.8474, 0.25, 1.64),  # 1
    (17.8793, 0.0372, None),
    (1.856, 0.3686, 1.55),
    (2.1077, 0.1272, None),
    (2.325, 0.5423, 1.55),  # 5
    (-13.9349, 0.025, None),
    (9.1928, 0.26, 1.67),
    (2.81, 0.3843, None),
    (11.6407, 0.4428, 1.65),
    (13.017, 0.285, None),  # 10
    (5.578, 0.3447, 1.55),
    (69.7384, 0.1251, None),
    (8.1669, 0.3727, 1.65),
    (4.0593, 0.1, None),
    (1.3073, 0.5482, 1.55),  # 15
    (1.1231, 0.275, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6506, None),  # 18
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
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))

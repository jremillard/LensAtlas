"""Miniature camera lens, 7 elements, 5.33 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0018, -0.00524, -0.01615, 0.050708, -0.1045, 0.12844, -0.09763, 0.044314, -0.01099, 0.001139),
    3: (-35.8308, -0.0887, 0.47217, -0.82228, 0.81952, -0.52382, 0.22646, -0.06681, 0.012256, -0.001),
    4: (10.9631, -0.13608, 0.15211, 0.53181, -1.8731, 2.63, -2.0377, 0.90624, -0.21651, 0.021554),
    5: (-1.1033, 0.079614, -0.60436, 1.2905, -1.2531, 0.44622, 0.16587, -0.20316, 0.066119, -0.0075),
    6: (-30.3926, 0.40721, -0.91655, 0.38332, 3.2183, -7.7114, 8.2299, -4.7257, 1.4211, -0.17656),
    7: (-38.8451, 0.43714, -1.0702, 1.4398, 1.3065, -6.5239, 8.6079, -5.5739, 1.8189, -0.24204),
    8: (-99.0, 0.30901, -0.879, 2.3451, -3.154, 1.8183, 0.39068, -1.151, 0.60351, -0.10848),
    9: (3.3998, -0.08963, 0.051732, 0.59061, -2.6449, 5.8706, -7.6486, 5.7983, -2.3367, 0.38375),
    10: (-29.8444, -0.07839, -0.54822, 1.321, -2.9117, 3.8092, -2.1064, -1.0406, 1.913, -0.65897),
    11: (-59.7009, 0.18148, -1.2674, 3.6334, -8.1167, 12.98, -13.935, 9.4683, -3.6436, 0.60393),
    12: (1.0459, 0.17817, -0.99175, 2.443, -3.6637, 3.5309, -2.1881, 0.8338, -0.176, 0.015659),
    13: (45.4166, -0.05998, -0.18471, 0.8082, -1.3641, 1.2394, -0.66722, 0.21382, -0.03777, 0.002836),
    14: (-99.0, -0.35739, 0.81152, -1.0105, 0.73083, -0.33151, 0.098042, -0.01866, 0.002096, -0.00011),
    15: (53.9162, -0.33782, 0.53595, -0.57357, 0.39589, -0.18171, 0.055197, -0.01061, 0.001164, -5.6e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7659, None),  # 1
    (1.7434, 1.0267, 1.55),
    (-8.1819, 0.03, None),
    (8.8047, 0.2, 1.67),
    (3.0674, 0.1246, None),  # 5
    (-5.7163, 0.2171, 1.64),
    (-3.5952, 0.053, None),
    (-500.0, 0.4396, 1.55),
    (3.5083, 0.4705, None),
    (2.7948, 0.2, 1.61),  # 10
    (2.6944, 1.0919, None),
    (-2.5514, 0.2, 1.55),
    (-11.9599, 0.03, None),
    (-115.9647, 0.47, 1.67),
    (15.2408, 0.0521, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.3045, None),  # 17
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

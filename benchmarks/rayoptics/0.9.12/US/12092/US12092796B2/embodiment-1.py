"""Miniature camera lens, 7 elements, 5.53 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.0296, -0.0011, -0.01198, 0.025248, -0.04114, 0.044546, -0.03527, 0.018573, -0.00558, 0.000707),
    3: (-99.0, -0.00397, 0.20556, -0.3523, 0.21754, 0.055226, -0.1503, 0.08163, -0.01886, 0.00159),
    4: (7.9321, -0.13506, 0.24846, 0.067086, -1.0046, 1.7665, -1.5208, 0.71572, -0.17614, 0.017749),
    5: (0.2399, -0.14668, 0.13515, 0.070332, 0.24212, -1.5225, 2.3299, -1.6233, 0.54224, -0.07054),
    6: (-92.3299, 0.1486, -0.18617, 0.44991, 0.28295, -2.6089, 4.0491, -2.8652, 0.98303, -0.13306),
    7: (-99.0, 0.19438, -0.13486, 0.37764, 0.42625, -3.1009, 5.2551, -4.2424, 1.6962, -0.27174),
    8: (5.738, -0.00038, -0.04556, 0.61863, -1.3908, 1.6537, -1.0667, 0.3074, 0.001665, -0.01331),
    9: (-2.9512, -0.06053, 0.066609, -0.06827, 0.31964, -1.0512, 1.8011, -1.7133, 0.85466, -0.17413),
    10: (99.0, -0.19429, -0.07431, -0.40807, 2.0844, -6.4562, 12.338, -14.328, 9.1508, -2.4071),
    11: (-99.0, -0.11971, -0.02286, -0.31676, 1.2761, -2.6125, 3.3239, -2.5759, 1.1375, -0.21593),
    12: (0.1675, 0.2443, -0.54081, 0.89995, -1.4388, 1.6704, -1.198, 0.4979, -0.10959, 0.009874),
    13: (-59.4912, 0.16434, -0.19157, 0.21968, -0.30702, 0.27467, -0.14409, 0.043894, -0.00724, 0.000501),
    14: (-52.5367, -0.05431, 0.12102, -0.00915, -0.12151, 0.10521, -0.04059, 0.008347, -0.00089, 3.93e-05),
    15: (-15.2952, -0.19131, 0.29798, -0.3777, 0.32676, -0.1831, 0.063656, -0.01311, 0.001463, -6.8e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6861, None),  # 1
    (1.768, 0.8901, 1.55),
    (-14.8529, 0.03, None),
    (5.6268, 0.2, 1.67),
    (2.5165, 0.171, None),  # 5
    (-5.9226, 0.2, 1.67),
    (-6.9963, 0.0707, None),
    (3.3522, 0.5151, 1.55),
    (2.9851, 0.6034, None),
    (-500.0, 0.2, 1.61),  # 10
    (500.0, 1.08, None),
    (-1.9793, 0.2, 1.55),
    (-2.3351, 0.1412, None),
    (-2.1943, 0.5985, 1.67),
    (-11.9689, 0.0303, None),  # 15
    (0.0, 0.12, 1.52),
    (0.0, 0.1497, None),  # 17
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

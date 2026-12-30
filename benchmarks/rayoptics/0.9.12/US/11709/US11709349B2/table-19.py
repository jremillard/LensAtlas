"""Miniature camera lens, 6 elements, 5.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0658, -0.00768, -0.00989, 0.029621, -0.09908, 0.18096, -0.20051, 0.13209, -0.04791, 0.007423),
    2: (0.0891, 0.038499, -0.02879, 0.082788, -0.17719, 0.23175, -0.19922, 0.11545, -0.04145, 0.007058),
    3: (99.0, 0.037339, 0.012174, 0.064553, -0.1571, 0.10184, 0.051506, -0.11692, 0.066856, -0.0134),
    4: (5.6013, 0.019274, 0.0742, -0.09404, 0.46794, -1.4671, 2.4798, -2.388, 1.2205, -0.25692),
    5: (-99.0, 0.056174, 0.09656, 0.38259, -2.1246, 6.1582, -10.74, 11.292, -6.5705, 1.6387),
    6: (-8.5851, -0.01359, 0.17114, -0.44088, 1.8177, -5.4216, 10.318, -11.865, 7.5596, -2.0315),
    7: (99.0, -0.20709, -0.26925, 0.92728, -4.1921, 10.678, -16.849, 15.528, -8.0255, 1.9367),
    8: (21.7627, -0.13564, -0.29697, 1.0032, -3.1505, 7.7141, -12.495, 11.976, -6.1355, 1.3046),
    9: (3.2108, 0.043101, -0.16864, 0.68288, -1.5895, 3.4512, -5.9464, 6.1531, -3.2934, 0.70283),
    10: (11.6369, 0.050265, -0.02246, 0.16186, -0.38467, 0.40989, -0.24285, 0.082984, -0.01533, 0.001186),
    11: (-42.3966, -0.07476, 0.028899, -0.00272, -0.0009, 0.000619, -0.00023, 4.91e-05, -5.3e-06, 2.25e-07),
    12: (15.2044, -0.05975, 0.003422, 0.002323, -0.00064, -0.00039, 0.00029, -8.6e-05, 1.31e-05, -8e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6012, 0.8664, 1.55),  # 1
    (-7.5182, 0.0596, None),
    (63.2537, 0.2336, 1.67),
    (3.3875, 0.484, None),
    (37.5835, 0.2245, 1.55),  # 5
    (4.9417, 0.5189, None),
    (12160.14, 0.3462, 1.65),
    (-5.9176, 0.1003, None),
    (-2.2708, 0.2067, 1.55),
    (-11.3815, 0.8688, None),  # 10
    (-5.2026, 0.704, 1.55),
    (-11.4616, 0.272, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.415, None),  # 14
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
print(json.dumps(out))

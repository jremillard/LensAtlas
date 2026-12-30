"""Miniature camera lens, 7 elements, 4.22 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0771, -0.00589, -0.00588, -0.02068, 0.062551, -0.10139, 0.092285, -0.04893, 0.013789, -0.00158),
    2: (2.2458, 0.021202, -0.13827, 0.17982, -0.15434, 0.061302, 0.00735, -0.01531, 0.004929, -0.00052),
    3: (-18.3149, 0.043279, -0.2657, 0.57395, -0.83373, 0.85031, -0.59798, 0.27733, -0.07557, 0.009099),
    4: (-14.6917, 0.007368, -0.18286, 0.47393, -0.76972, 0.89502, -0.7444, 0.42261, -0.14525, 0.022633),
    5: (-1.1196, -0.03285, -0.05833, 0.13316, -0.26597, 0.34523, -0.30515, 0.18425, -0.0665, 0.010577),
    6: (55.6559, -0.02382, -0.05367, 0.069685, -0.18509, 0.29331, -0.28377, 0.17663, -0.06529, 0.010666),
    7: (7.7831, 0.029473, -0.60161, 1.8718, -3.7774, 5.147, -4.3976, 2.2378, -0.6204, 0.071452),
    8: (7.2873, 0.084827, -0.63102, 1.4213, -2.0083, 1.9533, -1.1586, 0.36957, -0.05075, 0.000967),
    9: (10.3464, 0.089678, -0.26491, 0.22395, 0.031087, -0.33284, 0.41244, -0.25595, 0.082466, -0.01099),
    10: (15.977, 0.10548, -0.08422, 0.034871, -0.00732, -0.00061, 0.000761, -0.00016, 1.11e-05, 0.0),
    11: (2.1226, -0.06523, 0.13239, -0.24239, 0.25001, -0.15356, 0.057788, -0.01302, 0.001611, -8.4e-05),
    12: (-0.454, -0.14666, 0.42824, -0.6079, 0.45796, -0.2055, 0.057107, -0.00966, 0.000911, -3.7e-05),
    13: (-0.0258, -0.13918, 0.47142, -0.67168, 0.50459, -0.22231, 0.059688, -0.00963, 0.000859, -3.3e-05),
    14: (-79.8559, 0.053414, -0.07096, 0.015245, 0.009726, -0.00699, 0.001943, -0.00029, 2.24e-05, -7.2e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9335, 0.5976, 1.55),  # 1
    (5.3021, 0.1, None),
    (19.5007, 0.19, 1.67),
    (4.5692, 0.2051, None),
    (2.236, 0.4914, 1.55),  # 5
    (10.774, 0.6018, None),
    (-4.6588, 0.19, 1.65),
    (-5.7746, 0.2056, None),
    (13.0796, 0.7695, 1.55),
    (-8.4517, 0.4473, None),  # 10
    (-4.4441, 0.3834, 1.65),
    (-4.7584, 0.1491, None),
    (-2.591, 0.2294, 1.54),
    (4.3858, 0.44, None),  # 14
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

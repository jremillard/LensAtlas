"""Miniature camera lens, 5 elements, 4.215 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.7250428, 0.32844826, -0.21022251, 0.17605834, 0.0025083093, -0.04122085, -0.013731968),
    2: (-10.9999999, 0.11322691, -0.12080116, 0.19576856, -0.21763299, 0.055039962, 0.073490306),
    3: (9.000009, 0.095329921, 0.0081139742, 0.16872933, -0.7163738, 1.1173509, -0.46378883),
    4: (8.3302426, 0.038726567, 0.075345456, 0.12011422, -0.22857969, 0.48785031, 0.037935423),
    6: (-9.1423779, -0.060564327, -0.34733417, 0.99946226, -1.1633335, 0.20902204, 0.0),
    7: (6.73074, 0.078602641, -0.05822109, 0.14678758, -0.045350062, 0.0099110921, 0.0),
    8: (-6.0620981, -0.032823569, 0.012761805, -0.19613557, 0.21482833, -0.1120921, 0.018009003),
    9: (-6.0100235, 0.0043426677, 0.021566569, -0.070092625, 0.04200429, -0.010747341, 0.00026013084),
    10: (-11.000009, 0.0029225028, -0.041772951, 0.03309462, -0.011672417, 0.0018700662, -0.00011042574),
    11: (-11.000009, -0.074997924, 0.034795594, -0.014653071, 0.0040586241, -0.00065064959, 4.1316759e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.21421, 0.62, 1.5434),  # 1
    (-11.96651, 0.023, None),
    (-13.64142, 0.2, 1.63551),
    (3.78316, 0.061, None),
    (0.0, 0.337, None),  # 5
    (-2.70776, 0.594, 1.63551),
    (-3.10284, 0.442, None),
    (-1.5661, 0.43, 1.5434),
    (-1.43951, 0.656, None),
    (-8.72121, 0.251, 1.5434),  # 10
    (2.39998, 0.3, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.197, None),  # 13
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

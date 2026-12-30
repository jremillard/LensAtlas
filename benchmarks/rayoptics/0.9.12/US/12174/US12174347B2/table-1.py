"""Miniature camera lens, 6 elements, 3.11 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.0731, 0.10532, 2.7705, -69.13, 1071.0, -10978.0, 77547.0, -387160.0, 1384600.0, -3555400.0),
    2: (9.0011, -0.012817, -1.4475, 43.171, -796.37, 9513.4, -77332.0, 440560.0, -1787200.0, 5183200.0),
    3: (-6.7236, -0.16596, 0.57156, -8.994, 77.086, -424.86, 1527.7, -3574.0, 5237.6, -4364.9),
    4: (0.0, 0.076586, -4.3324, 36.779, -261.67, 1423.2, -5556.7, 15255.0, -29102.0, 37726.0),
    5: (0.0, 0.28285, -2.3374, -8.7673, 262.55, -2663.1, 16984.0, -74892.0, 235510.0, -533110.0),
    6: (89.8845, 0.18787, -1.1636, 6.0042, -31.48, 120.6, -314.22, 550.29, -638.87, 473.06),
    7: (-82.693, -0.41525, 0.15226, 1.4712, -7.0485, 16.814, -17.213, -1.9957, 22.13, -21.961),
    8: (0.0, -0.42901, 0.74381, -4.0672, 22.259, -87.618, 240.62, -466.04, 643.28, -631.54),
    9: (0.0, -0.024096, 0.19979, -1.2951, 4.2339, -8.6359, 10.815, -8.3573, 4.02, -1.193),
    10: (-1.0, 0.35579, -0.81451, 1.6534, -1.8833, -2.5587, 16.72, -37.319, 49.974, -44.341),
    11: (-81.9805, 0.012309, -0.32988, 0.44035, -0.15366, -0.30433, 0.51499, -0.40302, 0.19695, -0.064629),
    12: (-4.597, -0.12292, 0.083489, -0.069623, 0.069575, -0.057899, 0.03387, -0.01373, 0.0039075, -0.0007865),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3784, 0.3656, 1.55),  # 1
    (2.9084, 0.2614, None),
    (-10.617, 0.3641, 1.55),
    (-3.2344, 0.0401, None),
    (-7.5411, 0.2154, 1.68),  # 5
    (-61.1691, 0.1002, None),
    (6.3609, 0.2294, 1.67),
    (3.9489, 0.2931, None),
    (-2.7529, 0.6771, 1.55),
    (-0.7961, 0.2761, None),  # 10
    (-103.4599, 0.4449, 1.54),
    (0.9708, 0.5546, None),
    (0.0, 0.2165, 1.52),
    (0.0, 0.3023, None),  # 14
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

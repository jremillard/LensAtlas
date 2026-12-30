"""Miniature camera lens, 5 elements, 5.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.2268, 0.004598, 0.0054045, -0.0029469, -0.0099622, 0.029034, -0.03608, 0.02379, -0.0082671, 0.0011703),
    3: (-6.5933, -0.047877, 0.023138, -0.0010586, -0.0096526, 0.01235, -0.014383, 0.0091939, -0.0013835, -0.00059005),
    4: (48.5893, -0.072638, 0.058635, -0.053583, 0.18295, -0.45383, 0.64937, -0.54594, 0.25307, -0.05045),
    5: (11.3896, -0.023086, 0.017056, 0.12245, -0.36737, 0.64674, -0.72049, 0.5015, -0.19626, 0.033145),
    6: (28.4398, -0.043417, -0.072619, 0.26296, -0.65055, 1.0378, -1.0705, 0.68573, -0.24654, 0.038235),
    7: (-18.77, -0.042556, -0.024859, 0.028714, -0.022327, 0.007087, 0.0033497, -0.0040035, 0.0014686, -0.00018614),
    8: (-99.0, 0.0042423, -0.030502, 0.018245, -0.0087842, 0.0018242, 0.000239, -0.00023246, 5.4079e-05, -4.4312e-06),
    9: (-1.1709, 0.023897, -0.023204, 0.013251, -0.0051488, 0.0011897, -0.00013276, 2.4101e-06, 7.3473e-07, -4.4168e-08),
    10: (-97.7703, -0.13578, 0.037593, -0.0046005, 0.00022472, 1.0651e-05, -2.2753e-06, 1.4426e-07, -4.3758e-09, 5.3481e-11),
    11: (-5.9734, -0.061619, 0.020342, -0.0049126, 0.00083616, -9.691e-05, 7.2553e-06, -3.287e-07, 8.0808e-09, -8.1763e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4504, None),  # 1
    (1.9508, 0.7972, 1.55),
    (7.0264, 0.0813, None),
    (8.3679, 0.24, 1.67),
    (5.1135, 0.5771, None),  # 5
    (-10.5551, 0.6318, 1.57),
    (-11.7136, 0.5474, None),
    (52.9457, 0.9425, 1.55),
    (-3.2276, 0.6024, None),
    (18.9845, 0.6, 1.54),  # 10
    (1.6855, 0.4344, None),
    (0.0, 0.2963, 1.52),
    (0.0, 0.3896, None),  # 13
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
print(json.dumps(out))

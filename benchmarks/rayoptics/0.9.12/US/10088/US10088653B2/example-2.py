"""Miniature camera lens, 5 elements, 3.13 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.1934, 0.10317, 0.9513, -7.7813, 38.895, -109.86, 164.27, -101.05),
    2: (-24.2076, 0.18801, -0.30722, -0.79883, 7.0926, -27.52, 39.419, -15.973),
    3: (-1.0154, -0.2794, 1.2863, -14.384, 75.291, -223.47, 337.96, -187.18),
    4: (-112.6261, -0.19976, -0.66446, 8.5894, -53.083, 174.63, -293.76, 211.07),
    5: (-150.0124, -0.65552, 0.56711, 0.60565, -11.178, 36.173, -53.029, 30.089),
    6: (4.347, -0.67234, 1.011, -1.888, 2.4685, -1.5793, 0.43804, -0.044434),
    7: (-7.6019, -0.22896, 0.21485, -0.27488, 0.14744, -0.018371, -0.0061882, 0.0013253),
    8: (-10.4429, -0.38139, 0.72565, -0.65147, 0.32064, -0.08856, 0.012709, -0.00073129),
    9: (-1.1568, 0.22123, -0.052748, 0.0060959, -0.00034383, 8.7118e-06, 1.253e-08, 1.4964e-08),
    10: (-0.972, 0.012951, -0.027415, 0.0063843, -0.00062065, 2.7847e-05, -5.3167e-07, 2.4002e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.026, 0.4542, 1.5),  # 1
    (2.486, 0.2029, None),
    (-272.054, 0.2181, 1.54),
    (-20.0575, 0.2676, None),
    (-111.9075, 0.2304, 1.64),  # 5
    (5.2634, 0.299, None),
    (3.706, 0.6616, 1.54),
    (-1.2901, 0.2625, None),
    (-0.7922, 0.24, 1.54),
    (172.8736, 0.2053, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.3336, None),  # 12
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
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))

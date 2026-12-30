"""Wide-angle lens, 9 elements, 5.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.6041, 0.016962, -0.0073464, 0.0010978, -0.0011879, 0.00066945, -0.00021253),
    2: (-79.345, 0.0069737, -0.022989, 0.016424, -0.0052623, 0.00072448, -0.00017197),
    3: (-14.9758, -0.00089424, -0.013302, 0.015123, -0.0044415, 0.0010817, -0.00023988),
    4: (17.4234, 0.0033186, -0.02149, 0.014684, -0.0081177, 0.004629, -0.0009411),
    5: (-21.0792, -0.024729, 0.0034775, -0.011686, 0.0087005, -0.001583, -5.716e-05),
    6: (-6.86, -0.022572, 0.017086, -0.014634, 0.0094547, -0.0028463, 0.00030005),
    7: (-7.6714, -0.0081008, 0.0034082, -0.001438, 0.0004547, -9.6978e-05, 6.8724e-06),
    8: (-90.0, -0.016165, 0.0015055, -0.0008703, -0.00013367, 0.0001224, -2.4251e-05),
    9: (-33.4473, -0.014544, -0.0041359, 0.0047661, -0.0025538, 0.0005445, -4.0998e-05),
    10: (63.6277, -0.047729, 0.021917, -0.01212, 0.0036273, -0.00061254, 4.7998e-05),
    11: (-1.1838, 0.041106, -0.017508, 0.0021881, 0.00028383, -9.9938e-05, 7.1815e-06),
    12: (-1.4299, 0.027132, -0.021683, 0.0087683, -0.0020459, 0.00025445, -1.2586e-05),
    13: (-0.9986, -0.031992, 0.0047506, -0.001171, 0.00019113, -2.4947e-05, 1.1783e-06),
    14: (-55.4816, 0.017493, -0.011956, 0.0029165, -0.00044066, 3.7057e-05, -1.2816e-06),
    15: (0.8028, -0.0034488, 8.7345e-05, 9.8126e-05, -1.9929e-05, 1.7206e-06, -5.1318e-08),
    16: (-7.3642, 0.0050075, -0.00099573, 0.00059102, -0.00014901, 1.367e-05, -4.2328e-07),
    17: (43.8001, -0.033378, -0.0022411, 0.0014296, -0.00018733, 1.1718e-05, -3.0146e-07),
    18: (-5.841, -0.020465, 0.0027576, -0.00022241, 1.0575e-05, -2.7942e-07, 3.1093e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.3757, 0.3681, 1.54),  # 1
    (7.2707, 0.1, None),
    (9.204, 0.2679, 1.54),
    (16.0951, 0.0764, None),
    (6.3262, 0.2, 1.64),  # 5
    (4.3581, 0.3374, None),
    (8.7782, 0.7179, 1.54),
    (37.953, 0.3635, None),
    (10.4078, 0.6311, 1.54),
    (-24.6447, 0.103, None),  # 10
    (-2.9928, 0.2, 1.64),
    (-5.9703, 0.2022, None),
    (2.6038, 0.5888, 1.54),
    (8.3888, 0.6025, None),
    (-6.1854, 0.3149, 1.54),  # 15
    (-2.6334, 0.76, None),
    (-23.9282, 0.35, 1.54),
    (1.939, 0.4264, None),
    (0.0, 0.2, 1.52),
    (0.0, 0.3, None),  # 20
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

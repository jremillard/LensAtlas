"""Miniature camera lens, 7 elements, 4.38 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1663, -0.016249, 0.021884, -0.071745, 0.10561, -0.098009, 0.054504, -0.017485, 0.0029366, -0.00019351),
    2: (-41.7525, 0.011531, -0.052784, 0.12163, -0.27194, 0.37835, -0.30193, 0.13906, -0.035051, 0.0038068),
    3: (22.1735, 0.026759, -0.031955, 0.037386, -0.10329, 0.16678, -0.13054, 0.052909, -0.011252, 0.0011202),
    4: (-91.5011, -0.073827, 0.19493, -0.41035, 0.5568, -0.49153, 0.27624, -0.094354, 0.017458, -0.001228),
    5: (-1.5821, -0.15879, 0.18855, -0.3286, 0.4813, -0.40174, 0.14066, 0.027385, -0.036554, 0.0078312),
    6: (0.223, -0.068042, -0.11086, 0.6688, -2.2186, 4.7244, -6.3011, 5.0296, -2.1789, 0.39026),
    7: (72.2521, 0.032052, -0.018136, 0.050577, -0.31935, 0.89997, -1.3276, 1.0394, -0.36797, 0.035054),
    8: (59.3349, 0.021101, -0.15176, 0.93814, -3.4371, 7.6406, -10.563, 8.8836, -4.1614, 0.83919),
    9: (8.4253, -0.085208, 0.067818, -0.38099, 1.2035, -2.5823, 3.4027, -2.72, 1.1994, -0.22262),
    10: (87.8883, -0.092756, -0.0071058, 0.019291, 0.061231, -0.26832, 0.38406, -0.28051, 0.10513, -0.015769),
    11: (-99.0, -0.039571, -0.055637, 0.017238, 0.06907, -0.17322, 0.17963, -0.10134, 0.030131, -0.0036264),
    12: (1.9182, 0.046731, -0.068821, 0.059347, -0.045828, 0.02513, -0.0092051, 0.0021584, -0.00029069, 1.694e-05),
    13: (0.0152, -0.1015, 0.054742, -0.016469, 0.0042212, -0.0008615, 0.00012203, -1.0896e-05, 5.4725e-07, -1.174e-08),
    14: (0.0244, -0.14225, 0.069879, -0.027975, 0.0077626, -0.0014295, 0.00016755, -1.1658e-05, 4.2114e-07, -5.6013e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9536, 0.671, 1.55),  # 1
    (6.7799, 0.03, None),
    (9.9601, 0.4204, 1.55),
    (16.5349, 0.03, None),
    (2.7176, 0.235, 1.67),  # 5
    (2.0314, 0.1596, None),
    (9.631, 0.428, 1.54),
    (-14.2844, 0.3276, None),
    (-6.6198, 0.3722, 1.67),
    (-12.8299, 0.2651, None),  # 10
    (19.6796, 0.6088, 1.65),
    (-5.2791, 0.5967, None),
    (-4.0253, 0.3, 1.54),
    (3.4264, 0.3963, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.2992, None),  # 16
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))

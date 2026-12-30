"""Miniature camera lens, 7 elements, 7.07 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (-0.4675, 0.0095804, -0.00124, 0.004352, -0.002069, 0.0, 0.0, 0.0, 0.0),
    3: (-30.0, -0.010667, 0.020717, -0.01585, 0.0056846, 0.0, 0.0, 0.0, 0.0),
    4: (16.7337, 0.014534, 0.002912, 0.027912, -0.063056, 0.099329, -0.08487, 0.038243, -0.0069732),
    5: (-6.7424, 0.032392, -0.04818, 0.06848, -0.14304, 0.29405, -0.33977, 0.20053, -0.051252),
    6: (25.0, -0.028295, -0.01332, -0.37919, 0.52497, -0.2436, 0.012963, 0.0, 0.0),
    7: (25.0, -0.030525, 0.29405, -0.32412, -0.20615, 0.46221, -0.20114, 0.0, 0.0),
    8: (18.4867, -0.0010087, 0.53479, -0.2574, -0.62778, 0.84189, -0.32251, 0.0, 0.0),
    9: (25.0, -0.018317, 0.23391, -0.36553, 0.37071, -0.16756, 0.016818, 0.0, 0.0),
    10: (24.9993, -0.10107, -0.03534, 0.098746, -0.27198, 0.24337, -0.08424, 0.0, 0.0),
    11: (-3.5435, -0.04205, -0.01741, 0.054168, -0.12926, 0.13561, -0.07694, 0.02379, -0.0033859),
    12: (2.8682, 0.009001, -0.04653, 0.060757, -0.03535, 0.011726, -0.00236, 0.0002703, -1.3308e-05),
    13: (1.3871, 0.071223, -0.11574, 0.078927, -0.029367, 0.006537, -0.00087, 6.3847e-05, -1.868e-06),
    14: (-12.4239, -0.03599, 0.022675, -0.01797, 0.0066637, -0.00106, 5.03e-05, 3.7781e-06, -3.5044e-07),
    15: (0.9992, -0.12728, 0.12182, -0.07051, 0.024047, -0.00503, 0.000641, -4.5565e-05, 1.3826e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6005, None),  # 1
    (1.7031, 1.104, 1.55),
    (-15.3943, 0.0908, None),
    (-10.5425, 0.26, 1.67),
    (5.5504, 0.3319, None),  # 5
    (12.6516, 0.2444, 1.64),
    (-28.5027, 0.0696, None),
    (-4.8902, 0.3037, 1.55),
    (10.1436, 0.4163, None),
    (-15.4545, 0.32, 1.55),  # 10
    (-17.5028, 1.1561, None),
    (-4.456, 0.5789, 1.64),
    (-3.6956, 0.0344, None),
    (-3.8246, 0.3698, 1.54),
    (76.1286, 0.3401, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.5, None),  # 17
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))

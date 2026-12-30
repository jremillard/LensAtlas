"""Miniature camera lens, 9 elements, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.23043, 0.0067188, -0.0057966, 0.002336, -0.00044238, 3.5307e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-2.0204, 0.025826, -0.015851, -0.0016853, 0.0038759, -0.0013923, 0.00021497, -1.1796e-05, 0.0, 0.0),
    3: (-5.7273, 0.014857, 0.0042045, -0.0093613, 0.0033518, -0.00052133, 3.7273e-05, 0.0, 0.0, 0.0),
    4: (-9.9999, -0.23066, 0.28725, -0.16487, 0.047166, -0.0057362, -1.8313e-05, 4.4259e-05, 0.0, 0.0),
    5: (-5.2727, -0.26264, 0.30786, -0.18117, 0.058039, -0.009541, 0.00062917, 0.0, 0.0, 0.0),
    6: (1.1358, -0.092625, 0.089394, -0.051858, 0.017031, -0.0028787, 0.00019366, 0.0, 0.0, 0.0),
    7: (-3.1935, -0.01731, 0.0031569, 0.0016637, -0.0024003, 0.00092287, -0.00015423, 9.9927e-06, 0.0, 0.0),
    8: (6.7218, -0.015929, -0.00031052, 0.0016151, -0.0013797, 0.00045642, -8.0064e-05, 5.7055e-06, 0.0, 0.0),
    9: (3.9072, 0.0029007, -0.023314, 0.024975, -0.017269, 0.0072351, -0.0018012, 0.00023972, -1.2908e-05, 0.0),
    10: (-9.9951, 0.061616, -0.10981, 0.083937, -0.038423, 0.010658, -0.0017606, 0.00016009, -6.1598e-06, 0.0),
    11: (3.2676, 0.049776, -0.088378, 0.06091, -0.020413, 0.0022986, 0.00058966, -0.00023199, 2.9373e-05, -1.3504e-06),
    12: (9.38, -0.0016815, -0.011403, 0.003296, 0.0017373, -0.0013907, 0.0004059, -6.1479e-05, 4.7984e-06, -1.5273e-07),
    13: (-8.2142, 0.068156, -0.046904, 0.019682, -0.0063832, 0.0015087, -0.00023938, 2.3256e-05, -1.2041e-06, 2.4233e-08),
    14: (9.9868, 0.0061538, -0.020508, 0.014105, -0.0059493, 0.0015814, -0.00026365, 2.661e-05, -1.4765e-06, 3.4391e-08),
    15: (-0.87282, -0.037539, 0.0029451, 0.00043856, -0.00032763, 8.7928e-05, -1.3859e-05, 1.2488e-06, -5.8209e-08, 1.0839e-09),
    16: (-6.2167, 0.031785, -0.018028, 0.0049532, -0.00083904, 9.008e-05, -6.0819e-06, 2.4813e-07, -5.5507e-09, 5.1958e-11),
    17: (-9.9892, -0.025938, 0.0070611, -0.0020986, 0.00043086, -4.9879e-05, 3.3253e-06, -1.2812e-07, 2.6643e-09, -2.3229e-11),
    18: (4.4957, -0.0065879, 0.00089683, -0.00021834, 3.2837e-05, -2.7984e-06, 1.3483e-07, -3.5038e-09, 4.1899e-11, -1.2722e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.208, 0.58, 1.5444),  # 1
    (4.122, 0.05, None),
    (3.685, 0.401, 1.5444),
    (2.611, 0.05, None),
    (2.493, 0.304, 1.68),  # 5
    (3.473, 0.461, None),
    (5.963, 0.574, 1.5444),
    (8.339, 0.337, None),
    (39.106, 0.595, 1.551),
    (-6.143, 0.05, None),  # 10
    (-6.801, 0.38, 1.661),
    (-35.19, 0.566, None),
    (-6.898, 0.46, 1.5661),
    (-19.422, 0.054, None),
    (2.289, 0.622, 1.5444),  # 15
    (5.726, 1.784, None),
    (-3.303, 0.505, 1.5444),
    (21.561, 0.4, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.115, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

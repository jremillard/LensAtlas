"""Miniature camera lens, 7 elements, 5.31 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.028885, -0.0021511, 0.0023216, -0.003176, 0.00098102, -6.194e-05, -5.0465e-05, 0.0),
    3: (89.377, -0.0018868, -0.019353, 0.022047, -0.012689, 0.0035008, -0.00040541, 0.0),
    4: (-16.054, 0.033565, -0.046869, 0.03971, -0.017283, 0.0038158, -0.00030643, 0.0),
    5: (-3.2905, 0.0087825, -0.0062292, 0.00093386, 0.0053516, -0.0035454, 0.00070031, 0.0),
    7: (-69.212, -0.0081575, -0.019567, 0.013587, -0.010579, 0.0031533, -0.00023799, 0.0),
    8: (-11.539, -0.009906, -0.046041, 0.047879, -0.027427, 0.0077164, -0.00079657, 0.0),
    9: (-90.0, 0.041914, -0.09479, 0.073701, -0.029076, 0.0059251, -0.00049173, 0.0),
    10: (-44.537, -0.002977, -0.012035, -0.0087427, 0.0099197, -0.0031288, 0.00032986, 0.0),
    11: (-2.6716, 0.075467, -0.054801, 0.034842, -0.021724, 0.0079718, -0.0014695, 0.00010495),
    12: (-32.689, -0.07648, 0.056026, -0.02114, 0.0015321, 0.00098123, -0.00023292, 1.508e-05),
    13: (-4.9675, 0.039481, -0.031589, 0.0028437, 0.00080368, -0.00025928, 3.1976e-05, -1.4819e-06),
    14: (-0.9447, 0.067864, -0.067762, 0.022066, -0.0041799, 0.0004719, -2.9314e-05, 7.733e-07),
    15: (-6.2854, -0.16024, 0.055384, -0.01168, 0.0015807, -0.00012983, 5.8742e-06, -1.1247e-07),
    16: (-4.2759, -0.10493, 0.036081, -0.0087661, 0.0013478, -0.00012243, 5.9771e-06, -1.2028e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.459, None),  # 1
    (2.599, 0.754, 1.545),
    (17.569, 0.03, None),
    (3.356, 0.3, 1.669),
    (2.323, 0.437, None),  # 5
    (0.0, 0.179, None),
    (8.629, 0.325, 1.669),
    (4.86, 0.097, None),
    (5.722, 0.618, 1.544),
    (75.612, 0.513, None),  # 10
    (-6.594, 0.449, 1.566),
    (-14.769, 0.03, None),
    (1.627, 0.415, 1.544),
    (2.64, 0.773, None),
    (2.05, 0.435, 1.534),  # 15
    (1.299, 0.7, None),
    (0.0, 0.15, 1.517),
    (0.0, 0.437, None),  # 18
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
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
print(json.dumps(out))

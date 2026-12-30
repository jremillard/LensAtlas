"""Miniature camera lens, 6 elements, 6 mm, f/1.694. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.932667, 0.0075678, 0.0041252, -0.0053218, 0.0062053, -0.0047304, 0.0023784, -0.000756, 0.00013762, -1.1101e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (17.8346, -0.026327, 0.014756, -0.004123, -0.0026186, 0.0040352, -0.0025649, 0.0009131, -0.00017685, 1.4401e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (12.0419, -0.053249, 0.031986, -0.011471, 0.0032586, -0.0021292, 0.0014883, -0.00052317, 7.5783e-05, -1.5643e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (3.70601, -0.036478, 0.011969, 0.038063, -0.10369, 0.14457, -0.12216, 0.061979, -0.01733, 0.0020614, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (23.0084, -0.031615, 0.042751, -0.20656, 0.63581, -1.3737, 2.0904, -2.2639, 1.7409, -0.93055, 0.3261, -0.063385, 0.0019211, 0.0017199, -0.00024851),
    6: (-29.8461, -0.023698, -0.093948, 0.48481, -1.5092, 3.1083, -4.4708, 4.6088, -3.4475, 1.8738, -0.73233, 0.20044, -0.036453, 0.0039558, -0.00019375),
    7: (91.4621, -0.060663, -0.009343, 0.061626, -0.082677, 0.03949, 0.033595, -0.071626, 0.059349, -0.029554, 0.0095762, -0.0020389, 0.00027594, -2.1575e-05, 7.4315e-07),
    8: (-98.7793, -0.064224, -0.047919, 0.13268, -0.18275, 0.16866, -0.10794, 0.048639, -0.015504, 0.0034888, -0.00054817, 5.8603e-05, -4.0437e-06, 1.6141e-07, -2.8051e-09),
    9: (0.0364596, 0.01396, -0.048116, 0.051248, -0.041335, 0.023804, -0.0097736, 0.0028827, -0.00061413, 9.434e-05, -1.0324e-05, 7.8345e-07, -3.9114e-08, 1.1543e-09, -1.5244e-11),
    10: (0.367357, 0.050827, -0.023009, 0.01272, -0.0089835, 0.0048619, -0.001807, 0.00046608, -8.4918e-05, 1.1008e-05, -1.0089e-06, 6.3857e-08, -2.6531e-09, 6.506e-11, -7.1305e-13),
    11: (-4.37602, -0.095609, 0.025186, -0.002115, -0.0017778, 0.0012157, -0.00040629, 8.5384e-05, -1.2131e-05, 1.1997e-06, -8.3027e-08, 3.9539e-09, -1.2368e-10, 2.2913e-12, -1.9068e-14),
    12: (-2.40197, -0.10059, 0.045218, -0.016299, 0.0045232, -0.00094856, 0.00014993, -1.7894e-05, 1.6099e-06, -1.0819e-07, 5.3272e-09, -1.8588e-10, 4.3366e-12, -6.0482e-14, 3.8026e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.461, 0.96, 1.5444),  # 1
    (9.803, 0.149, None),
    (7.154, 0.32, 1.67),
    (3.909, 0.502, None),
    (14.239, 0.582, 1.5444),  # 5
    (-720.601, 0.389, None),
    (-38.629, 0.572, 1.5661),
    (21.022, 0.404, None),
    (4.204, 0.775, 1.5444),
    (-9.238, 0.587, None),  # 10
    (14.353, 0.718, 1.5346),
    (1.977, 0.63, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.394, None),  # 14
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

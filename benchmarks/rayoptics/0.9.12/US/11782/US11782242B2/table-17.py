"""Miniature camera lens, 8 elements, 6.52 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.00056873, -9.2546e-05, 0.0001883, -0.00010828, 3.6229e-05, -7.5636e-06, 9.6558e-07, -8.6476e-08, 0.0),
    2: (0.0, -0.0076408, 0.003252, -0.00072007, 3.9091e-05, 9.8343e-06, -1.2508e-06, 0.0, 0.0, 0.0),
    3: (0.0, -0.022117, 0.0068569, 0.00075719, -0.0017294, 0.0007826, -0.0001683, 1.5067e-05, 0.0, 0.0),
    4: (0.0, -0.015488, 0.0082047, -0.0048738, 0.0041744, -0.0023225, 0.00064231, -5.3812e-05, -4.1618e-06, 0.0),
    5: (-33.8213, 0.0011865, -0.0028774, 0.0036201, -0.0052232, 0.0054804, -0.0033787, 0.0012356, -0.00023803, 1.8454e-05),
    6: (0.0, -0.0056441, -0.00058853, -0.0078498, 0.014626, -0.014652, 0.0089453, -0.0032341, 0.00064318, -5.4074e-05),
    7: (0.0, -0.0067789, -0.0098298, 0.0060188, -0.0070983, 0.0056869, -0.0032987, 0.0012593, -0.00027865, 2.6441e-05),
    8: (0.0, 0.020665, -0.084486, 0.10003, -0.085752, 0.050511, -0.019721, 0.0048363, -0.00067332, 4.0746e-05),
    9: (0.0, 0.010337, -0.09103, 0.099546, -0.075897, 0.041049, -0.014792, 0.0032992, -0.00040476, 2.0582e-05),
    10: (0.0, -0.0061757, -0.03022, 0.025509, -0.014173, 0.0056997, -0.0015818, 0.00027821, -2.7234e-05, 1.1154e-06),
    11: (0.0, -0.0084406, 0.0041769, -0.0030025, 0.0011709, -0.0003435, 7.1711e-05, -9.7825e-06, 7.6354e-07, -2.5212e-08),
    12: (0.0, -0.043045, 0.014859, -0.0037048, 0.00061323, -6.6153e-05, 4.9148e-06, -2.4611e-07, 6.0662e-09, 4.863e-12),
    13: (-11.4116, 0.011208, -0.010345, 0.0030802, -0.00085758, 0.00017087, -2.1956e-05, 1.7289e-06, -7.5036e-08, 1.3621e-09),
    14: (0.0, 0.027696, -0.010041, 0.0012554, -5.4511e-05, -7.223e-06, 1.4651e-06, -1.1323e-07, 4.2236e-09, -6.2136e-11),
    15: (-2.412, -0.0079927, 0.00042652, 0.00024786, -4.1108e-05, 3.0273e-06, -1.2615e-07, 3.0783e-09, -4.1205e-11, 2.3487e-13),
    16: (0.0, -0.021805, 0.0035075, -0.00050527, 5.3464e-05, -3.8203e-06, 1.7369e-07, -4.7628e-09, 7.1568e-11, -4.5208e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8582, 0.9289, 1.55),  # 1
    (11.0381, 0.1668, None),
    (5.4595, 0.25, 1.68),
    (3.7013, 0.2656, None),
    (10.2146, 0.3387, 1.55),  # 5
    (14.2829, 0.2655, None),
    (-33.927, 0.58, 1.57),
    (-8.5751, 0.0935, None),
    (-16.0951, 0.3461, 1.68),
    (-2130.8451, 0.5972, None),  # 10
    (81.6122, 0.5, 1.57),
    (575.6253, 0.4546, None),
    (3.4066, 0.695, 1.55),
    (40.3144, 0.9075, None),
    (-3.6219, 0.5856, 1.54),  # 15
    (6.2241, 0.1949, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.643, None),  # 18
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

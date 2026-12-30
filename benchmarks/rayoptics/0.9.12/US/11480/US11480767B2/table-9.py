"""Miniature camera lens, 8 elements, 6.754 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.17258, -0.0020829, 0.0011275, -0.00021228, -6.0553e-05, 3.5441e-05, -4.3647e-06, 0.0, 0.0, 0.0),
    2: (-9.9648, -0.34163, 0.51211, -0.4277, 0.22049, -0.071664, 0.014328, -0.0016111, 7.8053e-05, 0.0),
    3: (-9.9233, -0.46989, 0.77481, -0.71464, 0.41643, -0.15856, 0.039314, -0.0060984, 0.00053487, -2.0088e-05),
    4: (-7.5928, -0.34913, 0.71917, -0.8479, 0.6539, -0.33891, 0.11682, -0.025613, 0.0032226, -0.00017644),
    5: (-4.8823, -0.14578, 0.24243, -0.22948, 0.13203, -0.048802, 0.011366, -0.0015261, 9.0892e-05, 0.0),
    6: (0.7142, -0.011446, -0.04468, 0.075785, -0.071981, 0.040042, -0.013591, 0.0027793, -0.00031459, 1.509e-05),
    7: (10.0, -0.0075379, 0.0017018, -0.0013164, 0.0034692, -0.0037226, 0.0019187, -0.00053016, 7.5548e-05, -4.352e-06),
    8: (10.0, -0.017107, 0.0027789, 0.0042199, -0.0071263, 0.0050929, -0.0021201, 0.00051542, -6.7921e-05, 3.764e-06),
    9: (10.0, -0.017107, -0.033769, 0.049546, -0.038077, 0.018011, -0.0052884, 0.00091858, -8.506e-05, 3.1973e-06),
    10: (-4.0154, -0.03247, -0.019905, 0.032034, -0.024118, 0.010912, -0.0029776, 0.00047527, -4.0557e-05, 1.4218e-06),
    11: (0.33047, -0.00013043, -0.0060429, 0.0094597, -0.0078703, 0.0034233, -0.00079896, 0.0001011, -6.4543e-06, 1.5878e-07),
    12: (5.3519, -0.024988, 0.016158, -0.0078346, 0.0023965, -0.00047497, 6.5465e-05, -6.0415e-06, 3.2509e-07, -7.5082e-09),
    13: (-0.69443, -0.024621, 0.0076834, -0.0037755, 0.00098346, -0.0001523, 1.4275e-05, -7.8642e-07, 2.3364e-08, -2.8874e-10),
    14: (-8.3415, 0.024848, -0.0080551, 0.00066137, 8.7531e-05, -2.8635e-05, 3.3459e-06, -2.0656e-07, 6.6078e-09, -8.5791e-11),
    15: (4.6952, -0.042089, 0.010573, -0.0023, 0.00037236, -3.7398e-05, 2.2615e-06, -8.0613e-08, 1.5646e-09, -1.2774e-11),
    16: (-10.0, -0.025156, 0.005688, -0.0010567, 0.00012796, -9.7032e-06, 4.5579e-07, -1.2793e-08, 1.9515e-10, -1.2333e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.107, 1.127, 1.5441),  # 1
    (3.275, 0.05, None),
    (3.037, 0.35, 1.6032),
    (2.548, 0.111, None),
    (1.969, 0.339, 1.5661),  # 5
    (2.919, 0.495, None),
    (16.008, 0.645, 1.5441),
    (-419.18, 0.46, None),
    (-10876.632, 0.497, 1.551),
    (-8.573, 0.09, None),  # 10
    (-3.921, 0.551, 1.68),
    (-7.989, 0.325, None),
    (2.95, 0.662, 1.551),
    (7.883, 1.38, None),
    (-21.945, 0.5, 1.5441),  # 15
    (3.657, 0.5, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.257, None),  # 18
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

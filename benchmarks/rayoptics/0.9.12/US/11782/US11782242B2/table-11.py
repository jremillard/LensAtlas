"""Miniature camera lens, 8 elements, 6.55 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0025, 0.00021484, 0.001509, -0.0028097, 0.0031981, -0.0021877, 0.00091164, -0.00022648, 3.0706e-05, -1.7493e-06),
    2: (-0.7588, -0.0092518, 0.0060243, -0.003528, 0.0016793, -0.00047886, 1.2743e-05, 3.6735e-05, -1.0314e-05, 9.2e-07),
    3: (0.286, -0.023214, 0.0088873, 0.00042642, -0.0042701, 0.0040521, -0.0021125, 0.00065074, -0.00011008, 7.9129e-06),
    4: (0.1904, -0.015177, 0.0084464, -0.0035266, 0.0018498, -0.0009616, 0.0005036, -0.00023234, 7.0313e-05, -9.107e-06),
    5: (-29.5081, -0.00029146, -0.00027409, -0.0008123, 0.0032162, -0.0042951, 0.0032468, -0.001373, 0.00031267, -2.9805e-05),
    6: (0.0, -0.0069282, -0.0012245, -0.0013793, 0.0034335, -0.0033826, 0.0018838, -0.0005615, 8.3862e-05, -4.5465e-06),
    7: (0.0, -0.009358, -0.012026, 0.016438, -0.023778, 0.02132, -0.012259, 0.0043103, -0.0008397, 6.861e-05),
    8: (0.0, 0.002767, -0.041227, 0.043872, -0.035788, 0.01981, -0.0073591, 0.0017774, -0.00025346, 1.6209e-05),
    9: (0.0, -0.0018453, -0.052415, 0.041776, -0.020409, 0.0055323, -0.00024773, -0.00028951, 7.6164e-05, -6.1133e-06),
    10: (0.0, -0.004199, -0.030448, 0.022031, -0.0099984, 0.0031051, -0.00061008, 6.3976e-05, -1.9332e-06, -1.1211e-07),
    11: (0.0, -0.011396, 0.0058736, -0.004031, 0.0017174, -0.00053167, 0.00011107, -1.4733e-05, 1.1175e-06, -3.6371e-08),
    12: (0.0, -0.045565, 0.017588, -0.0057639, 0.0016162, -0.00036496, 5.8037e-05, -5.7478e-06, 3.1313e-07, -7.1461e-09),
    13: (-10.1302, 0.007691, -0.0076966, 0.0019994, -0.00055665, 0.00011501, -1.5331e-05, 1.2506e-06, -5.5873e-08, 1.0346e-09),
    14: (0.0, 0.026552, -0.0093269, 0.0011625, -6.3165e-05, -2.6534e-06, 7.8557e-07, -6.2392e-08, 2.3129e-09, -3.3639e-11),
    15: (-2.2805, -0.0091636, 0.00099404, 0.00014372, -3.1904e-05, 2.6298e-06, -1.2096e-07, 3.2881e-09, -4.9619e-11, 3.1991e-13),
    16: (0.0, -0.023976, 0.0043027, -0.00068345, 7.8043e-05, -5.9914e-06, 2.9662e-07, -9.0628e-09, 1.5584e-10, -1.1574e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.833, 0.9374, 1.55),  # 1
    (11.3811, 0.1479, None),
    (5.5445, 0.25, 1.68),
    (3.6837, 0.2769, None),
    (10.5121, 0.3344, 1.55),  # 5
    (12.021, 0.2553, None),
    (550.0, 0.6762, 1.57),
    (-11.5138, 0.1756, None),
    (-14.8262, 0.3, 1.68),
    (-117.0183, 0.5225, None),  # 10
    (29.9571, 0.4898, 1.57),
    (68.1325, 0.4958, None),
    (3.4423, 0.6937, 1.55),
    (32.3103, 0.9653, None),
    (-3.6177, 0.5004, 1.54),  # 15
    (6.199, 0.159, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6433, None),  # 18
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

"""Miniature camera lens, 7 elements, 6.52 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.725, -0.0004783, -0.00047776, 1.3389e-05, -4.1345e-05, 1.4369e-05, -5.041e-06, 1.0017e-06, -8.9718e-08, 2.9705e-09),
    2: (-99.0, 0.014711, -0.01885, 0.010461, -0.0038669, 0.00095375, -0.00015414, 1.5692e-05, -9.1252e-07, 2.3162e-08),
    3: (78.9646, 0.019552, -0.018155, 0.010992, -0.0039591, 0.00091774, -0.00013735, 1.2778e-05, -6.7641e-07, 1.5562e-08),
    4: (-1.5766, 0.014054, -0.0098763, 0.0041132, 0.00014371, -0.00058023, 0.00020832, -3.7471e-05, 3.5066e-06, -1.3545e-07),
    5: (-6.86, 0.0063972, -0.0050339, -0.002359, 0.003147, -0.0011742, 0.00022307, -2.3081e-05, 1.1385e-06, -1.4542e-08),
    6: (51.7634, 0.0021223, -0.04398, 0.041703, -0.018143, 0.0043094, -0.0005716, 3.7688e-05, -6.333e-07, -3.0576e-08),
    7: (11.4021, 0.017332, -0.051107, 0.047694, -0.020637, 0.0046757, -0.00054287, 2.5689e-05, 0.0, 0.0),
    8: (-99.0, 0.0080466, -0.012448, 0.0074328, -0.0031062, 0.00081737, -0.00011629, 6.7949e-06, 0.0, 0.0),
    9: (-4.9054, -0.028214, 0.015522, -0.0052044, 0.00054097, 0.00039431, -0.00014667, 1.4883e-05, 0.0, 0.0),
    10: (0.4653, -0.063897, 0.027255, -0.014078, 0.0047121, -0.0013914, 0.00036636, -7.3942e-05, 0.0, 0.0),
    11: (-99.0, -0.02471, 0.0021671, -0.0065959, 0.0036493, -0.0013627, 0.00015128, 0.0, 0.0, 0.0),
    12: (23.0336, -0.027449, 0.013531, -0.017219, 0.015931, -0.0098222, 0.0036421, -0.00074008, 6.4457e-05, 0.0),
    13: (82.5452, -0.087319, 0.026665, -0.0093828, 0.0044604, -0.0018044, 0.00039525, -3.1655e-05, 0.0, 0.0),
    14: (-24.2224, -0.040032, 0.0066626, -0.00049699, -0.0002451, 7.4112e-05, -8.8767e-06, 4.3216e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.336, 1.2845, 1.55),  # 1
    (10.3067, 0.1, None),
    (25.422, 0.45, 1.67),
    (7.2588, 0.129, None),
    (3.7291, 0.9262, 1.55),  # 5
    (17.6785, 0.025, None),
    (10.5161, 0.7903, 1.55),
    (-24.9419, 0.025, None),
    (3.557, 0.38, 1.67),
    (2.0452, 0.8953, None),  # 10
    (-100.0, 0.7578, 1.67),
    (-9.2048, 0.5576, None),
    (-19.0497, 0.7493, 1.55),
    (4.3384, 0.1656, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.5543, None),  # 16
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

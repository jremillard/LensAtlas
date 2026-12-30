"""Miniature camera lens, 6 elements, 3.94 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0234, -0.00042273, -0.0072302, 0.071161, -0.25774, 0.51654, -0.62892, 0.45743, -0.18334, 0.030835),
    2: (-85.5313, -0.099919, 0.40223, -0.92213, 1.3911, -1.3076, 0.56996, 0.1189, -0.23124, 0.06996),
    4: (-6.0036, -0.17306, 0.54868, -0.80064, -0.24247, 4.2695, -9.9362, 11.717, -7.2084, 1.8403),
    5: (-1.5577, -0.089457, 0.25337, 0.099941, -2.7156, 10.612, -22.897, 29.884, -22.184, 7.2924),
    6: (-96.2233, -0.09463, -0.052614, 0.72128, -5.8652, 24.258, -59.138, 84.696, -66.14, 21.816),
    7: (-3.9533, -0.11113, -0.16505, 1.0981, -4.4051, 10.232, -15.0, 13.687, -7.0949, 1.603),
    8: (-0.7849, -0.23, 0.13792, -0.51487, 1.9042, -4.4388, 5.9233, -4.3904, 1.7015, -0.2748),
    9: (65.834, -0.21879, 0.14613, -0.37491, 1.0277, -1.7006, 1.6593, -0.92243, 0.26981, -0.032279),
    10: (-49.5, -0.059877, 0.01046, -0.27767, 0.74308, -0.97618, 0.74769, -0.3439, 0.087856, -0.0094937),
    11: (-6.9455, -0.13239, 0.21441, -0.41652, 0.52809, -0.38273, 0.16336, -0.040999, 0.0056202, -0.0003256),
    12: (-3.0162, -0.16814, 0.020964, 0.07297, -0.049102, 0.015484, -0.0028348, 0.0003091, -1.8673e-05, 4.8154e-07),
    13: (-10.3769, -0.15922, 0.11603, -0.065021, 0.025806, -0.0071475, 0.0013313, -0.00015826, 1.0873e-05, -3.2859e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5571, 0.7784, 1.55),  # 1
    (13.0338, 0.137, None),
    (0.0, -0.0849, None),
    (4.9332, 0.2, 1.67),
    (2.3477, 0.2778, None),  # 5
    (19.2433, 0.3964, 1.55),
    (-51.1558, 0.2185, None),
    (-11.9023, 0.3, 1.67),
    (-37.1979, 0.2661, None),
    (355.9846, 0.67, 1.55),  # 10
    (-1.2084, 0.231, None),
    (-3.1983, 0.3154, 1.54),
    (1.4119, 0.2454, None),
    (0.0, 0.1101, 1.52),
    (0.0, 0.6288, None),  # 15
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

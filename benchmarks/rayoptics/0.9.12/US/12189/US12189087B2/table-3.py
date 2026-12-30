"""Miniature camera lens, 10 elements, 5.57 mm, f/1.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.01145, 0.020658, -0.017142, 0.0072962, -0.0016491, 0.00018876, -8.6197e-06),
    2: (0.0, -0.032361, 0.023016, -0.01294, 0.004572, -0.0009609, 0.00010994, -5.2806e-06),
    3: (0.0, 0.030632, 0.0029811, -0.0087282, 0.0034642, -0.00060369, 4.5792e-05, -9.8137e-07),
    4: (0.0, 0.069376, -0.02989, 0.012743, -0.005897, 0.0018279, -0.00030195, 2.022e-05),
    5: (0.0, -0.032527, 0.00099905, 0.0030782, -0.0023856, 0.00092818, -0.00017509, 1.2535e-05),
    6: (0.0, -0.043261, 0.015463, -0.012454, 0.0067965, -0.0020201, 0.00033606, -2.4031e-05),
    7: (0.0, 0.0061612, -0.0053774, 0.0032498, -0.0030135, 0.0013437, -0.00026973, 2.1154e-05),
    8: (0.0, 0.0026316, 0.0014051, -0.00056448, -0.00081419, 0.00055409, -0.00013634, 1.3093e-05),
    9: (0.0, 0.0026322, -0.016421, 0.0043034, -0.0027478, 0.0014214, -0.00030828, 2.5086e-05),
    10: (0.0, 0.0027517, -0.014353, 0.0050065, -0.0020429, 0.00068856, -0.00011096, 6.9272e-06),
    11: (0.0, -0.036629, -0.0028923, 0.010224, -0.0043511, 0.00070886, -2.9965e-05, -1.6744e-06),
    12: (0.0, -0.049929, 0.0056818, 0.0030016, -0.0013802, 0.00014835, 7.5239e-06, -1.3701e-06),
    13: (0.0, -0.009375, 0.0033448, -0.00014184, -7.4807e-05, 1.4271e-05, -1.0224e-06, 2.6514e-08),
    14: (0.0, 0.0033062, 0.0023915, -0.00049119, 6.4448e-05, -3.4123e-06, -1.0985e-07, 1.2479e-08),
    15: (0.0, 0.01864, -0.010882, 0.0035632, -0.00069268, 7.5145e-05, -4.2324e-06, 9.7418e-08),
    16: (0.0, -0.016669, -0.0039457, 0.0025003, -0.00047306, 4.4344e-05, -2.0942e-06, 3.9709e-08),
    17: (-1.0, -0.02237, 0.003026, -0.00029811, 2.1679e-05, -1.0539e-06, 2.9933e-08, -3.7123e-10),
    18: (0.0, 0.01434, -0.0028048, 0.00032588, -2.4356e-05, 1.1057e-06, -2.7118e-08, 2.7379e-10),
    19: (-1.0, 0.018178, -0.0010389, 6.1369e-05, -8.0503e-06, 7.2462e-07, -2.9941e-08, 4.5376e-10),
    20: (0.0, 0.0022185, -0.00040753, 2.6969e-05, -1.0529e-06, 2.3424e-08, -2.6644e-10, 1.1772e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.9967, 0.7538, 1.55),  # 1
    (4.7204, 0.0363, None),
    (14.2332, 0.21, 1.67),
    (19.0836, 0.0208, None),
    (2.8649, 0.2169, 1.66),  # 5
    (2.7381, 0.177, None),
    (4.6493, 0.3018, 1.6),
    (5.9268, 0.6806, None),
    (59.7033, 0.21, 1.64),
    (55.1785, 0.1548, None),  # 10
    (53.889, 0.2186, 1.58),
    (8.7943, 0.147, None),
    (-9.5433, 0.6968, 1.63),
    (-3.4931, 0.0218, None),
    (-10.2117, 0.2922, 1.58),  # 15
    (-314.0659, 0.1354, None),
    (4.0637, 1.0259, 1.59),
    (-12.4215, 1.3533, None),
    (-2.2223, 0.21, 1.65),
    (-124.6192, 0.02, None),  # 20
    (0.0, 0.21, 1.52),
    (0.0, 0.64, None),  # 22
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

"""Miniature camera lens, 10 elements, 5.44 mm, f/1.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.01455, 0.027773, -0.022173, 0.0088879, -0.0018823, 0.00020157, -8.6078e-06),
    2: (0.0, -0.027976, 0.018744, -0.010534, 0.0037325, -0.00078104, 8.8549e-05, -4.2099e-06),
    3: (0.0, 0.028243, 0.0048562, -0.009533, 0.0037322, -0.00067392, 5.6781e-05, -1.6857e-06),
    4: (0.0, 0.070437, -0.033161, 0.015402, -0.0068741, 0.0020026, -0.00031398, 2.0152e-05),
    5: (0.0, -0.028779, -0.0050946, 0.0075108, -0.004292, 0.0014322, -0.0002502, 1.7288e-05),
    6: (0.0, -0.045556, 0.016433, -0.012844, 0.0070296, -0.0021331, 0.00036495, -2.685e-05),
    7: (0.0, 0.0074568, -0.0091987, 0.0072542, -0.0053091, 0.002078, -0.00039264, 2.9601e-05),
    8: (0.0, 0.0012603, 0.004214, -0.0030091, 0.0003771, 0.00022625, -8.8449e-05, 1.0186e-05),
    9: (0.0, -0.00060308, -0.014019, 0.0032184, -0.0023312, 0.0012865, -0.00028222, 2.2952e-05),
    10: (0.0, 0.0057844, -0.01591, 0.0055369, -0.0021749, 0.00071344, -0.00011398, 7.102e-06),
    11: (0.0, -0.036044, -0.0035874, 0.010841, -0.0046032, 0.00074956, -3.09e-05, -1.8975e-06),
    12: (0.0, -0.050799, 0.0062743, 0.0026134, -0.0012522, 0.00012903, 8.5209e-06, -1.3608e-06),
    13: (0.0, -0.0091256, 0.0033175, -0.00012424, -8.0646e-05, 1.5177e-05, -1.0891e-06, 2.8375e-08),
    14: (-1.0, -0.0014328, 0.0037937, -0.001244, 0.00025321, -2.8845e-05, 1.6154e-06, -3.4742e-08),
    15: (0.0, 0.018181, -0.010376, 0.0033092, -0.00062681, 6.6309e-05, -3.6443e-06, 8.1892e-08),
    16: (0.0, -0.016964, -0.0037624, 0.0024409, -0.00046225, 4.3263e-05, -2.0381e-06, 3.8526e-08),
    17: (-1.0, -0.021519, 0.002879, -0.00027964, 2.0124e-05, -9.7379e-07, 2.7652e-08, -3.4355e-10),
    18: (0.0, 0.01309, -0.0026014, 0.00029983, -2.2246e-05, 1.0057e-06, -2.4589e-08, 2.4748e-10),
    19: (-1.0, 0.020334, -0.0019859, 0.00023743, -2.4507e-05, 1.5411e-06, -5.0141e-08, 6.4328e-10),
    20: (0.0, 0.0035819, -0.00059831, 3.8442e-05, -1.4929e-06, 3.4582e-08, -4.176e-10, 1.919e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.9532, 0.7425, 1.55),  # 1
    (5.0988, 0.0337, None),
    (14.5255, 0.21, 1.67),
    (14.5768, 0.02, None),
    (2.8458, 0.2124, 1.67),  # 5
    (2.6713, 0.1767, None),
    (4.6139, 0.3027, 1.58),
    (6.0252, 0.6397, None),
    (37.1486, 0.2106, 1.66),
    (-92.6709, 0.1425, None),  # 10
    (-127.5842, 0.2129, 1.58),
    (8.0828, 0.1734, None),
    (-8.0368, 0.7212, 1.63),
    (-3.2302, 0.02, None),
    (-10.0161, 0.21, 1.58),  # 15
    (-61.2579, 0.1258, None),
    (4.2477, 0.8938, 1.58),
    (-14.572, 1.4429, None),
    (-2.1109, 0.21, 1.58),
    (-63.8017, 0.0225, None),  # 20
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

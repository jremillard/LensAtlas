"""Wide-angle lens, 9 elements, 3.32 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.037757, -0.0104, 0.0029207, -0.00056859, 7.1944e-05, -5.1481e-06, 1.5475e-07),
    2: (0.0, 0.0094685, -0.0050971, 0.0021442, -0.00063621, 0.00010167, -8.1198e-06, 2.5787e-07),
    3: (0.0, -0.049957, 0.0048321, 0.0077849, -0.0043151, -0.00030706, 0.00042106, -5.8431e-05),
    4: (0.0, 0.0038856, 0.052522, -0.092199, 0.19844, -0.20316, 0.10827, -0.022337),
    5: (0.0, 0.0044138, 0.021073, -0.05103, 0.091077, -0.094046, 0.052256, -0.012792),
    6: (0.0, 0.0045485, -0.0097989, 0.042018, -0.07624, 0.07604, -0.037702, 0.0069137),
    8: (0.0, -0.0029637, -0.0038323, -0.0038055, 0.0073491, -0.0079675, 0.0039851, -0.00072113),
    9: (0.0, -0.053535, -0.0090094, 0.014663, -0.017341, 0.011022, -0.0039429, 0.00060171),
    10: (0.0, -0.047393, -0.02435, 0.014857, -0.0028791, -0.00093007, 0.000752, -0.00012524),
    11: (0.0, -0.043344, -0.012053, 0.012713, -0.0041459, 0.00042571, 9.0042e-05, -1.8304e-05),
    12: (0.0, -0.081805, 0.048807, -0.017299, 0.0035859, -0.00037723, 7.9305e-06, 1.2053e-06),
    13: (0.0, -0.15722, 0.063964, -0.015178, 0.0010055, 0.00049191, -0.00012703, 9.129e-06),
    14: (-1.1868, -0.071755, 0.0085884, 0.00091072, -0.00073719, 0.00015762, -1.5358e-05, 5.8076e-07),
    15: (0.0, 0.029399, -0.025495, 0.008825, -0.0012573, 3.0603e-05, 8.9684e-06, -6.2371e-07),
    16: (-0.8831, -0.12915, 0.0054448, 0.0077953, -0.0024214, 0.00033669, -2.3956e-05, 7.0868e-07),
    17: (-1.0181, -0.1593, 0.04454, -0.0070474, 0.00063916, -3.0754e-05, 5.8496e-07, 1.6703e-09),
    18: (-0.9373, -0.053578, 0.029229, -0.0061505, 0.00065712, -3.5852e-05, 8.4908e-07, -3.8159e-09),
    19: (0.0, -0.030756, 0.0070859, -0.00099906, 8.3485e-05, -4.1861e-06, 1.176e-07, -1.4336e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (380.5504, 0.6663, 1.57),  # 1
    (4.5741, 0.2928, None),
    (1.9529, 0.2932, 1.67),
    (1.8572, 0.7086, None),
    (8.627, 0.3247, 1.54),  # 5
    (-436.2334, 0.0419, None),
    (0.0, 0.2342, None),
    (18.7141, 0.7543, 1.54),
    (-3.767, 0.3836, None),
    (8.8904, 0.3376, 1.67),  # 10
    (6.1598, 0.1174, None),
    (5.7772, 0.541, 1.54),
    (3.9354, 0.2308, None),
    (2.3673, 1.0306, 1.54),
    (-4.1285, 0.4672, None),  # 15
    (2.8075, 0.25, 1.67),
    (2.5088, 0.433, None),
    (-3.5536, 0.25, 1.67),
    (6.5051, 0.193, None),
    (0.0, 0.21, 1.52),  # 20
    (0.0, 0.54, None),  # 21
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

"""Miniature camera lens, 7 elements, 8.9 mm, f/1.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.43  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-4.7254, 0.020151, -0.0024368, 0.00032754, 0.00014688, -0.0001217, 4.3072e-05, -8.711e-06, 9.6706e-07, -4.7169e-08),
    3: (15.6388, -0.0022541, 0.0011258, -0.001158, 0.00091949, -0.00048095, 0.00015632, -3.0522e-05, 3.274e-06, -1.4946e-07),
    4: (54.5957, -0.0012804, 0.0019246, -0.00076088, 0.00048822, -0.00026038, 9.6815e-05, -2.1669e-05, 2.6443e-06, -1.3507e-07),
    5: (4.6796, 0.00054741, 0.0019604, -1.14e-05, -0.00043763, 0.00050259, -0.0002758, 8.8424e-05, -1.5261e-05, 1.1169e-06),
    6: (54.1233, -0.0077701, 0.0011283, -0.0014391, 0.0012171, -0.0007549, 0.00031218, -8.2396e-05, 1.2662e-05, -8.774e-07),
    7: (98.7361, -0.008295, 0.002226, -0.0025705, 0.0019914, -0.0011099, 0.00041352, -0.00010016, 1.4225e-05, -9.1582e-07),
    8: (99.0, -0.021049, 0.0054161, -0.0070806, 0.0059933, -0.0035163, 0.0013472, -0.00032198, 4.336e-05, -2.504e-06),
    9: (31.8613, -0.021278, 0.0062808, -0.0053236, 0.0031967, -0.0013557, 0.00038448, -6.8688e-05, 6.9808e-06, -3.0353e-07),
    10: (45.2624, -0.017942, 0.0047858, -0.0012327, 0.00017897, -1.5936e-05, 9.3918e-07, -1.0664e-07, 1.6069e-08, -8.5945e-10),
    11: (-92.4672, -0.019734, 0.0045946, -0.00081488, 9.4365e-05, -6.627e-06, 2.0055e-07, 5.2299e-09, -4.5261e-10, 3.7608e-12),
    12: (-3.6312, -0.0098796, 0.00019869, 4.9115e-05, -4.436e-06, -1.3282e-06, 2.4383e-07, -1.7482e-08, 6.4811e-10, -1.0395e-11),
    13: (33.5435, 0.00111, -0.0014339, 0.00024392, -1.5229e-05, -8.3553e-07, 1.8437e-07, -1.1176e-08, 3.0505e-10, -3.2068e-12),
    14: (-3.7922, -0.018685, 0.0028785, -0.00021523, 1.0137e-05, -3.1993e-07, 6.7816e-09, -9.2749e-11, 7.3934e-13, -2.6085e-15),
    15: (-73.7106, -0.011512, 0.0015148, -0.00011736, 5.5688e-06, -1.6419e-07, 2.8137e-09, -2.2432e-11, -1.7119e-15, 7.8482e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.9605, None),  # 1
    (3.1004, 1.115, 1.55),
    (13.0395, 0.2156, None),
    (19.2881, 0.4471, 1.67),
    (7.3805, 0.3983, None),  # 5
    (14.8465, 0.4031, 1.55),
    (20.6847, 0.45, None),
    (90.0, 0.4392, 1.67),
    (25.376, 0.6064, None),
    (20.8641, 0.7631, 1.65),  # 10
    (15.0359, 0.7556, None),
    (5.9046, 1.017, 1.55),
    (-36.6045, 1.6682, None),
    (-4.4117, 0.6651, 1.54),
    (10.4516, 0.5258, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.3136, None),  # 17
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

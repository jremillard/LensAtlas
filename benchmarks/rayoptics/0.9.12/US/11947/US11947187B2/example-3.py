"""Miniature camera lens, 8 elements, 9.4 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.46  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0416, 0.00073651, -0.001713, 0.0025891, -0.0022713, 0.0012429, -0.00042983, 9.0981e-05, -1.0731e-05, 5.3261e-07),
    3: (4.5013, -0.0087916, 0.01304, -0.012483, 0.0092042, -0.0048596, 0.0017987, -0.00044053, 6.3052e-05, -3.9291e-06),
    4: (13.782, -0.0065026, 0.013334, -0.010686, 0.0064631, -0.0027864, 0.00090915, -0.00022268, 3.4817e-05, -2.4159e-06),
    5: (2.7344, 7.1573e-05, 0.0078635, -0.0071085, 0.0070357, -0.0048967, 0.0024282, -0.00075474, 0.00012702, -8.6252e-06),
    6: (17.692, -0.0092632, 0.0029582, -0.00097743, 0.0027676, -0.0028434, 0.0018239, -0.00065892, 0.00012208, -9.1259e-06),
    7: (24.0018, -0.0092903, 0.004456, -0.0048868, 0.0061993, -0.0041506, 0.0017387, -0.00041587, 4.8592e-05, -1.6472e-06),
    8: (-99.0, -0.011063, -0.016044, 0.017065, -0.016165, 0.010579, -0.0045233, 0.0012388, -0.00019807, 1.391e-05),
    9: (25.0769, -0.013711, -0.013575, 0.013988, -0.013726, 0.0082447, -0.002868, 0.00058063, -6.4879e-05, 3.0695e-06),
    10: (9.9946, -0.027004, 0.0016651, 0.0061537, -0.0093032, 0.0059099, -0.0020037, 0.000372, -3.5367e-05, 1.291e-06),
    11: (-34.4288, -0.029621, 0.0084214, -0.003673, 0.0012065, -0.00038506, 0.00011929, -2.8576e-05, 3.8775e-06, -2.0532e-07),
    12: (-49.077, -0.028596, -0.0016152, 0.0042009, -0.0027113, 0.00090719, -0.00017867, 2.1022e-05, -1.4053e-06, 4.37e-08),
    13: (50.0, -0.026883, -0.0007576, 0.0035596, -0.0018136, 0.0004953, -7.7786e-05, 7.0611e-06, -3.4663e-07, 7.1609e-09),
    14: (1.4401, -0.0020093, -0.013702, 0.0041393, -0.0007462, 8.6252e-05, -5.9496e-06, 2.2196e-07, -3.5584e-09, 5.8555e-12),
    15: (24.9351, 0.015008, -0.016398, 0.0047241, -0.00086132, 0.00010703, -8.7795e-06, 4.4821e-07, -1.2818e-08, 1.5636e-10),
    16: (-1.2265, -0.0056821, 0.0007878, 6.0842e-05, -1.5401e-05, 1.2487e-06, -5.6909e-08, 1.5666e-09, -2.4482e-11, 1.6749e-13),
    17: (22.1426, -0.01611, 0.0023932, -0.00025587, 1.9682e-05, -1.1158e-06, 4.5533e-08, -1.2423e-09, 1.9822e-11, -1.3722e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.8453, None),  # 1
    (2.6884, 0.9849, 1.55),
    (9.4405, 0.05, None),
    (10.6125, 0.33, 1.68),
    (5.0493, 0.2835, None),  # 5
    (8.3536, 0.4179, 1.55),
    (10.4107, 0.5513, None),
    (-63.8446, 0.33, 1.57),
    (-139.8107, 0.0964, None),
    (115.9055, 0.3968, 1.68),  # 10
    (244.387, 0.8218, None),
    (24.472, 0.4023, 1.57),
    (85.6165, 0.8802, None),
    (7.8122, 0.3828, 1.55),
    (21.6917, 1.22, None),  # 15
    (-3.9815, 0.5107, 1.54),
    (32.6105, 0.5272, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.9089, None),  # 19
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

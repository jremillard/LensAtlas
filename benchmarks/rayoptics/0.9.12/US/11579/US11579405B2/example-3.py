"""Miniature camera lens, 7 elements, 8.9 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.43  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-4.7168, 0.020178, -0.0024848, 0.00035211, 0.0001697, -0.00015382, 5.9226e-05, -1.2895e-05, 1.5276e-06, -7.8036e-08),
    3: (16.9106, -0.0015794, 0.00083893, -0.0010319, 0.00086824, -0.00046866, 0.00015686, -3.1587e-05, 3.4998e-06, -1.6553e-07),
    4: (56.7243, -0.00019156, 0.001339, -0.00041114, 0.00028826, -0.0001706, 7.1024e-05, -1.743e-05, 2.284e-06, -1.2357e-07),
    5: (4.9397, 0.00093756, 0.0021161, -0.00091988, 0.00075324, -0.00034745, 9.033e-05, -5.0279e-06, -2.3619e-06, 3.8098e-07),
    6: (52.6657, -0.0070412, 0.00017767, 7.6077e-05, -0.00040482, 0.00038257, -0.00019522, 5.6408e-05, -8.569e-06, 5.1035e-07),
    7: (99.0, -0.007552, 0.0015917, -0.0017856, 0.0013012, -0.00068028, 0.00023568, -5.4214e-05, 7.531e-06, -4.993e-07),
    8: (-99.0, -0.020153, 0.0029446, -0.0041027, 0.0035323, -0.0021582, 0.00086421, -0.00021635, 3.0506e-05, -1.8404e-06),
    9: (99.0, -0.019924, 0.0048085, -0.004453, 0.0028767, -0.0012871, 0.00038095, -7.0509e-05, 7.3934e-06, -3.3104e-07),
    10: (37.9902, -0.015918, 0.004354, -0.0010933, 0.0001168, 7.2197e-06, -4.2831e-06, 5.9156e-07, -3.5782e-08, 7.8634e-10),
    11: (-95.7248, -0.019088, 0.0047314, -0.00087146, 0.00010046, -6.2281e-06, 1.7674e-08, 2.6578e-08, -1.6491e-09, 3.1629e-11),
    12: (-3.9879, -0.0098383, 0.0003641, 7.8161e-05, -2.2333e-05, 2.4319e-06, -1.8689e-07, 1.0716e-08, -3.5589e-10, 4.7974e-12),
    13: (64.0265, 0.001058, -0.0016704, 0.00035484, -3.908e-05, 2.1778e-06, -5.093e-08, -2.1473e-10, 2.8544e-11, -3.1178e-13),
    14: (-4.7457, -0.019934, 0.0030637, -0.00022882, 1.0558e-05, -3.186e-07, 6.295e-09, -7.813e-11, 5.4851e-13, -1.6445e-15),
    15: (-99.0, -0.01123, 0.0013962, -9.4175e-05, 3.273e-06, -3.3982e-08, -1.5735e-09, 6.4061e-11, -9.2108e-13, 4.847e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.9299, None),  # 1
    (3.1018, 1.0689, 1.55),
    (13.0542, 0.2503, None),
    (18.5734, 0.4278, 1.67),
    (7.1961, 0.3969, None),  # 5
    (14.6301, 0.4037, 1.55),
    (20.6034, 0.44, None),
    (-619.8996, 0.4493, 1.67),
    (38.5393, 0.6734, None),
    (20.6011, 0.7798, 1.65),  # 10
    (13.9294, 0.7308, None),
    (5.0512, 0.9721, 1.55),
    (200.0, 1.7652, None),
    (-4.4234, 0.6261, 1.54),
    (11.4279, 0.5054, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.293, None),  # 17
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

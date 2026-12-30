"""Miniature camera lens, 8 elements, 4.464 mm, f/1.786. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.049, 0.0236, -0.0005, 0.0212, -0.0582, 0.091, -0.0876, 0.0501, -0.0161, 0.0021),
    2: (2.3743, -0.0341, 0.0124, -0.0159, 0.0539, -0.1457, 0.2109, -0.1724, 0.0747, -0.0134),
    3: (-4.7433, -0.0903, 0.1464, -0.4011, 1.2168, -2.3765, 2.8712, -2.0841, 0.8352, -0.1419),
    4: (-6.2925, -0.064, 0.1056, -0.2184, 0.6866, -1.4618, 1.9598, -1.5772, 0.6971, -0.128),
    5: (-9.8916, -0.0468, 0.0408, -0.3674, 1.1028, -2.1258, 2.5819, -1.9021, 0.7734, -0.1315),
    6: (-8.1202, -0.0882, 0.1009, -0.3414, 0.6842, -1.0456, 1.0799, -0.6903, 0.2467, -0.038),
    7: (6.2729, -0.2387, 0.2563, -0.8267, 1.9817, -3.1645, 3.2115, -1.9744, 0.6695, -0.0962),
    8: (-14.0886, -0.1771, 0.1332, -0.3174, 0.5995, -0.7506, 0.6128, -0.3086, 0.0857, -0.0099),
    9: (-27.606, -0.0394, 0.066, -0.1566, 0.1728, -0.1182, 0.0592, -0.0224, 0.0052, -0.0005),
    10: (-1.377, 0.1197, -0.1836, 0.1515, -0.0866, 0.0397, -0.0128, 0.0025, -0.0003, 0.0),
    11: (-3.6588, 0.0779, -0.1747, 0.136, -0.0766, 0.0296, -0.0071, 0.001, -0.0001, 0.0),
    12: (6.1498, -0.0023, 0.0059, -0.0058, 0.0019, -0.0003, 0.0, 0.0, 0.0, 0.0),
    13: (-3.7814, 0.0568, -0.086, 0.0552, -0.0201, 0.0044, -0.0006, 0.0, 0.0, 0.0),
    14: (-38.0361, 0.1393, -0.1879, 0.1196, -0.043, 0.0092, -0.0012, 0.0001, 0.0, 0.0),
    15: (-118.819, -0.0868, -0.0198, 0.0691, -0.0393, 0.0111, -0.0018, 0.0002, 0.0, 0.0),
    16: (-1.2415, -0.1931, 0.0997, -0.0352, 0.0084, -0.0014, 0.0002, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.791, 0.707, 1.546),  # 1
    (8.405, 0.164, None),
    (18.861, 0.23, 1.677),
    (4.655, 0.248, None),
    (7.026, 0.449, 1.546),  # 5
    (13.274, 0.167, None),
    (6.094, 0.254, 1.677),
    (5.928, 0.368, None),
    (-5.979, 0.592, 1.546),
    (-1.592, 0.025, None),  # 10
    (-9.315, 0.245, 1.546),
    (-9.139, 0.025, None),
    (-8.585, 0.4, 1.546),
    (-7.907, 0.213, None),
    (-6.024, 0.35, 1.546),  # 15
    (2.018, 0.166, None),
    (0.0, 0.21, 1.518),
    (0.0, 0.64, None),  # 18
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

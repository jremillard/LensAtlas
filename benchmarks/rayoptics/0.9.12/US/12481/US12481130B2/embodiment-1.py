"""Camera lens, 7 elements, 4.735 mm, f/1.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.00077121, 0.00776, -0.017288, 0.020541, -0.013409, 0.004533, -0.00065274, 0.0, 0.0),
    2: (0.0, -0.019648, 0.027868, -0.035469, 0.034202, -0.022505, 0.0086912, -0.0017094, 0.00011491, 0.0),
    3: (0.0, -0.051873, 0.082424, -0.073583, 0.05874, -0.041364, 0.022282, -0.0069494, 0.00092066, 0.0),
    4: (0.0, -0.055089, 0.10575, -0.12989, 0.15191, -0.14339, 0.095205, -0.037699, 0.0070234, 0.0),
    5: (0.0, -0.061896, 0.01875, -0.063262, 0.11948, -0.13685, 0.081725, -0.0219, 0.0019297, 0.0),
    6: (0.0, -0.042185, 0.014744, -0.050038, 0.11409, -0.16107, 0.14345, -0.081956, 0.028461, -0.0044839),
    7: (0.0, -0.047329, 0.11345, -0.39517, 0.82102, -1.0775, 0.89449, -0.45668, 0.13022, -0.015735),
    8: (0.0, -0.13342, 0.14866, -0.17122, 0.087126, 0.0045407, -0.032908, 0.019601, -0.0054037, 0.00061801),
    9: (0.0, -0.2246, 0.24253, -0.19642, 0.081349, -0.017321, 0.0054808, -0.002759, 0.0006805, -5.9584e-05),
    10: (0.0, -0.2543, 0.17432, -0.082011, 0.01881, -0.0052248, 0.0050961, -0.0022756, 0.00042428, -2.8803e-05),
    11: (-0.20475, -0.065755, -0.032238, 0.045613, -0.018104, -0.0060735, 0.0078504, -0.0029765, 0.00052797, -3.6606e-05),
    12: (0.0, 0.10789, -0.13227, 0.09816, -0.046443, 0.013553, -0.0024159, 0.0002561, -1.4817e-05, 3.5949e-07),
    13: (0.0, -0.078966, -0.042184, 0.047281, -0.016115, 0.002947, -0.00032196, 2.1088e-05, -7.66e-07, 1.1888e-08),
    14: (-0.44508, -0.1097, 0.020389, 0.0010527, -0.0018164, 0.00053084, -8.4306e-05, 7.8275e-06, -3.9531e-07, 8.3481e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.084, 0.809, 1.545),  # 1
    (12.064, 0.196, None),
    (13.483, 0.24, 1.67),
    (4.236, 0.268, None),
    (6.29, 0.24, 1.67),  # 5
    (6.496, 0.241, None),
    (21.26, 0.534, 1.545),
    (16.733, 0.159, None),
    (5.201, 0.4, 1.5661),
    (4.597, 0.255, None),  # 10
    (2.591, 0.593, 1.545),
    (-10.715, 0.669, None),
    (-5.065, 0.39, 1.5346),
    (2.807, 0.204, None),
    (0.0, 0.21, 1.5163),  # 15
    (0.0, 0.481, None),  # 16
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

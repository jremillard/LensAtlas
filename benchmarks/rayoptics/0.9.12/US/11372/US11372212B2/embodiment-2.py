"""Miniature camera lens, 6 elements, 4.098 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (45.893, 0.21591, -0.39224, -0.57347, 3.9976, -6.5152, 4.3808, -0.80649, 1.3194, -1.4092),
    2: (-222.79, -0.0731, 0.43223, -2.3457, 8.0157, -16.187, 21.325, -17.16, 6.9489, -0.6788),
    3: (3.0909, -0.29038, 0.2806, -2.4179, 9.3505, -21.591, 31.281, -27.814, 13.555, -2.7413),
    4: (1.3086, -0.24449, 0.10374, -1.0763, 4.1236, -9.36, 12.569, -9.7165, 4.0002, -0.69503),
    5: (249.69, -0.010748, -0.11385, 1.3146, -7.0039, 19.129, -31.514, 31.586, -17.393, 3.9785),
    6: (-27.609, -0.49686, 1.1013, -0.72141, -10.845, 46.913, -94.175, 105.11, -62.587, 15.486),
    7: (-11.803, -0.57534, 1.6971, -5.5801, 13.204, -23.02, 30.23, -27.213, 14.251, -3.2213),
    8: (-2.3746, -1.302, 1.4113, 4.1005, -32.001, 87.061, -117.4, 80.036, -23.895, 1.5636),
    9: (-1.5764, 0.86725, -10.676, 65.264, -260.42, 638.74, -968.22, 894.86, -465.87, 105.04),
    10: (-0.27373, 2.7341, -14.195, 81.87, -317.0, 793.98, -1267.3, 1243.7, -683.11, 160.18),
    11: (-95.987, -17.326, 47.963, -90.135, 297.03, -866.99, 1486.3, -1453.3, 764.01, -168.71),
    12: (-5.9923, -11.142, 52.474, -217.33, 686.4, -1497.6, 2138.1, -1891.3, 935.45, -196.98),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.793, 0.303, 1.5467),  # 1
    (-6.952, 0.031, None),
    (2.689, 0.428, 1.6781),
    (2.025, 0.231, None),
    (-390.879, 0.604, 1.5467),  # 5
    (-3.6, 0.617, None),
    (4.001, 0.256, 1.6516),
    (2.635, 0.276, None),
    (7.39, 0.826, 1.5467),
    (-2.683, 0.583, None),  # 10
    (3.207, 0.426, 1.5461),
    (1.104, 0.637, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.226, None),  # 14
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

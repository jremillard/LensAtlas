"""Miniature camera lens, 7 elements, 4.592 mm, f/1.793. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.2398, 5e-05, 0.0225, -0.0553, 0.0791, -0.0725, 0.0408, -0.0137, 0.0019, 0.0),
    2: (6.0424, -0.0363, 0.0343, 0.0144, -0.1124, 0.1667, -0.1307, 0.054, -0.0092, 0.0),
    3: (-1.7137, -0.0472, 0.041, 0.0264, -0.116, 0.1895, -0.1701, 0.0827, -0.0161, 0.0),
    4: (-0.2358, -0.0167, -0.01, 0.0564, -0.0195, -0.1069, 0.2279, -0.1897, 0.0625, 0.0),
    5: (-0.0716, -0.0169, -0.0047, -0.1892, 0.6295, -1.0256, 0.9612, -0.4977, 0.1127, 0.0),
    6: (-1.1573, 0.0199, -0.1372, 0.1444, -0.0555, 0.1408, -0.2746, 0.2067, -0.0539, 0.0),
    7: (-28.459, 0.0213, -0.1017, 0.0611, 0.0456, 0.018, -0.1503, 0.1307, -0.0346, 0.0),
    8: (-2.3038, -0.0386, 0.0394, -0.1206, 0.2443, -0.4112, 0.4746, -0.3301, 0.1229, -0.018207),
    9: (-3.3254, -0.1025, 0.044, -0.1067, 0.238, -0.3262, 0.2409, -0.0929, 0.0146, 0.0),
    10: (-25.215, -0.0274, -0.1331, 0.1909, -0.1562, 0.0771, -0.0231, 0.0041, -0.0003, 0.0),
    11: (23.202, 0.1679, -0.2882, 0.2414, -0.1422, 0.0533, -0.0119, 0.0015, -8e-05, 0.0),
    12: (-49.948, 0.0068, -0.0175, 0.0027, 0.0001, -0.0001, 4e-05, -6e-06, 4e-07, 0.0),
    13: (-1.9292, -0.2614, 0.126, -0.0405, 0.0094, -0.0015, 0.0002, -9e-06, 2e-07, 0.0),
    14: (-0.8288, -0.1737, 0.0652, -0.0206, 0.0046, -0.0007, 6e-05, -3e-06, 7e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7493, 0.708, 1.546),  # 1
    (7.7627, 0.025, None),
    (3.6883, 0.23, 1.667),
    (2.4524, 0.3551, None),
    (39.914, 0.23, 1.667),  # 5
    (22.4233, 0.025, None),
    (6.6877, 0.3582, 1.546),
    (17.1426, 0.3932, None),
    (10.0343, 0.3525, 1.656),
    (6.5555, 0.252, None),  # 10
    (-324.8644, 0.6107, 1.656),
    (12.286, 0.0342, None),
    (1.9518, 0.8257, 1.536),
    (1.7567, 0.2187, None),
    (0.0, 0.21, 1.518),  # 15
    (0.0, 0.635, None),  # 16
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

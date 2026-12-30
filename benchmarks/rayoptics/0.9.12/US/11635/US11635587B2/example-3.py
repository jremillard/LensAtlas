"""Miniature camera lens, 7 elements, 6 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.009150742, 0.04049141, -0.08731692, 0.1192862, -0.1040792, 0.05808425, -0.02004009, 0.003892169, -0.0003259019),
    3: (0.0, -0.01935426, -0.03348826, 0.1318769, -0.2092355, 0.1984865, -0.1177012, 0.04264877, -0.008614908, 0.0007392554),
    4: (0.0, -0.03018013, 0.009220281, 0.07337861, -0.1491288, 0.160602, -0.1052038, 0.04174606, -0.00916273, 0.0008481002),
    5: (0.0, -0.003811334, 0.01603758, 0.04989992, -0.1432832, 0.2094367, -0.182891, 0.09672251, -0.02853416, 0.003676668),
    6: (0.0, -0.0280041, -0.07657328, 0.1902288, -0.287785, 0.2661115, -0.1505095, 0.04902664, -0.007694755, 0.0003344298),
    7: (0.0, -0.03014295, -0.02134739, 0.004407642, 0.04942049, -0.09330147, 0.08215917, -0.03958092, 0.01013245, -0.001077323),
    8: (0.0, 0.03019231, -0.1129202, 0.1451732, -0.1194406, 0.06421202, -0.02156607, 0.004329875, -0.0004751641, 2.193501e-05),
    9: (0.0, 0.09814787, -0.208276, 0.1952191, -0.1160455, 0.04644636, -0.01204952, 0.001912398, -0.0001678893, 6.235382e-06),
    10: (0.0, 0.1094561, -0.2074618, 0.1670775, -0.07935525, 0.02433211, -0.00486936, 0.0006138619, -4.420186e-05, 1.383962e-06),
    11: (16.4, 0.04632825, -0.1081383, 0.08222513, -0.0345505, 0.009083893, -0.001526586, 0.0001590424, -9.346665e-06, 2.366816e-07),
    12: (0.0, 0.03111593, -0.0416242, 0.01842882, -0.005897741, 0.001293129, -0.0001836771, 1.612198e-05, -7.939241e-07, 1.675304e-08),
    13: (0.0, 0.04323965, -0.01784015, 0.002744398, -0.0001532936, -2.159023e-05, 5.691686e-06, -5.73872e-07, 2.849376e-08, -5.622106e-10),
    14: (0.0, -0.1091282, 0.04740471, -0.01148147, 0.001744305, -0.0001734799, 1.139949e-05, -4.794964e-07, 1.170801e-08, -1.259539e-10),
    15: (-10.9, -0.0466282, 0.01334122, -0.002163037, 0.0001369883, 9.628293e-06, -2.40553e-06, 1.797055e-07, -6.201218e-09, 8.34587e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7649, None),  # 1
    (2.0741, 0.9053, 1.544),
    (6.838, 0.0844, None),
    (9.483, 0.3, 1.671),
    (4.8541, 0.4558, None),  # 5
    (13.6257, 0.3068, 1.671),
    (12.415, 0.2978, None),
    (-24.4084, 0.4689, 1.544),
    (-6.5781, 0.2079, None),
    (-9.0141, 0.3994, 1.671),  # 10
    (-15.9057, 0.4746, None),
    (4.9797, 0.5056, 1.535),
    (81.5273, 0.6542, None),
    (-63.8017, 0.65, 1.535),
    (2.3801, 0.7677, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.1179, None),  # 17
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

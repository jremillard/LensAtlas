"""Miniature camera lens, 6 elements, 4.75 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.9583361, -0.002599315, -0.01766263, 0.03845096, -0.08080036, 0.09522731, -0.07053398, 0.0315444, -0.007597685, 0.0007502824),
    3: (-19.55116, 0.04693722, -0.1571992, 0.1718491, -0.1714782, 0.1638573, -0.1128146, 0.04835225, -0.01144787, 0.001136998),
    4: (-9.746335, 0.03189055, -0.08072227, 0.07970342, -0.1071444, 0.1700883, -0.1515291, 0.07368491, -0.0188857, 0.001999237),
    5: (0.0, -0.1272386, 0.3602637, -0.7674024, 1.152067, -1.190408, 0.7991689, -0.3271606, 0.07363495, -0.006960701),
    6: (0.0, -0.1188277, 0.4088527, -0.7703182, 1.069017, -1.079563, 0.7246795, -0.295346, 0.06520327, -0.005889967),
    7: (2.273952, -0.02438403, 0.09878548, 0.01001639, -0.3655509, 0.8075429, -0.9461994, 0.6479892, -0.2426357, 0.03870514),
    8: (-4.69083, -0.09235077, 0.05884048, -0.1312114, 0.185407, -0.160232, 0.07205141, -0.0128301, 0.0, 0.0),
    9: (-0.2409372, -0.07731614, 0.03452915, -0.08776598, 0.1078346, -0.07482348, 0.02661431, -0.003564333, 0.0, 0.0),
    10: (-0.4037058, -0.01509636, 0.08578322, -0.137365, 0.0959407, -0.03825074, 0.007783989, -0.0005841415, 0.0, 0.0),
    11: (-5.467714, 0.07183422, -0.1051033, 0.06600289, -0.02631338, 0.007283295, -0.001306053, 0.00010717, 0.0, 0.0),
    12: (0.0, 0.1489146, -0.2461887, 0.1463393, -0.05245886, 0.0114432, -0.00134732, 6.486474e-05, 0.0, 0.0),
    13: (0.0, 0.1082736, -0.1691604, 0.09340813, -0.0291527, 0.00526295, -0.0005036725, 1.96743e-05, 0.0, 0.0),
    14: (6.105084, -0.2323917, 0.1073645, -0.02520042, 0.003369148, -0.0002525384, 9.467401e-06, -1.258334e-07, 0.0, 0.0),
    15: (-8.872203, -0.117926, 0.0588189, -0.01763826, 0.003210348, -0.0003488632, 2.060221e-05, -5.035002e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.3926, None),  # 1
    (2.0542, 0.5117, 1.544),
    (2.6975, 0.1002, None),
    (2.415, 0.7107, 1.544),
    (19.9746, 0.0305, None),  # 5
    (30.886, 0.25, 1.671),
    (4.5936, 0.3898, None),
    (5.7121, 0.322, 1.671),
    (7.8172, 0.5418, None),
    (-10.6935, 0.4537, 1.535),  # 10
    (-2.6678, 0.0623, None),
    (0.0, 0.4088, 1.661),
    (0.0, 0.2034, None),
    (8.6408, 0.4804, 1.535),
    (1.6326, 0.4, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.5204, None),  # 17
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

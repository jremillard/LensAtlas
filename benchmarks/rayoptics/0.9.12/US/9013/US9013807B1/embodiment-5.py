"""Miniature camera lens, 6 elements, 2.84 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-8.7502, -0.087837, -0.14586, -0.074148, -0.22226, 0.67606, -0.90247),
    2: (-16.907, -0.048697, -0.2202, 0.088589, -0.28603, 0.23588, 0.22982),
    4: (-20.0, 0.20725, -0.16768, 0.098324, -0.17203, 0.54971, -0.39286),
    5: (-45.517, -0.010836, 0.022593, 0.1897, -0.49855, 0.56366, 0.11251),
    6: (-10.669, -0.38751, 0.02787, 0.18825, -0.27223, 0.29962, 0.0),
    7: (-11.947, -0.22305, -0.17012, 0.046161, -0.13169, 0.070192, 0.0),
    8: (1.8182, 0.033009, -0.056545, -0.31323, 0.31242, -0.12764, 0.06201),
    9: (-2.2685, -0.010261, -0.041149, 0.026911, 0.023504, 0.019066, 0.0),
    10: (-6.3453, 0.081742, -0.031512, -0.024047, 0.002001, 0.003483, 0.0),
    11: (-25.751, -0.041044, 0.12077, -0.119, 0.063582, -0.018311, 0.0021243),
    12: (-1.0, -0.30776, 0.0773, 0.014285, -0.0060844, -0.00059161, 0.00024098),
    13: (-3.9569, -0.14736, 0.059485, -0.015754, 0.0016032, 6.9521e-05, -2.0609e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.946, 0.384, 1.544),  # 1
    (-1.637, -0.078, None),
    (0.0, 0.103, None),
    (-9.24, 0.265, 1.634),
    (2.425, 0.343, None),  # 5
    (5.936, 0.381, 1.535),
    (6.63, 0.197, None),
    (-3.0, 0.524, 1.535),
    (-0.727, 0.12, None),
    (-1.416, 0.28, 1.64),  # 10
    (-1.732, 0.1, None),
    (1.932, 0.28, 1.544),
    (0.667, 0.6, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.295, None),  # 15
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

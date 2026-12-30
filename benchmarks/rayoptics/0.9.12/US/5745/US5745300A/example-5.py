"""Zoom lens, 25 elements, 5.82 to 46.58 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 28
EPD = 0.29  # no value depends on it

POSITIONS = {  # d17, d24, d27, d47
    1: (1.59, 37.46, 3.76, 3.52455),
    2: (24.39, 11.57, 6.85, 3.518645),
    3: (36.96, 2.08, 3.76, 3.563851),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -2.239e-07, 4.607e-11, 1.335e-13),
}  # fmt: skip


def rows(d17, d24, d27, d47):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (59.63, 2.5, 1.77621),  # 1
        (36.96, 23.54, None),
        (768.34, 2.0, 1.73234),
        (62.18, 13.5, None),
        (-126.36, 2.0, 1.60548),  # 5
        (196.25, 0.2, None),
        (77.24, 6.2, 1.81265),
        (200.88, 1.9, None),
        (303.62, 10.7, 1.48915),
        (-81.6, 11.7, None),  # 10
        (97.9, 2.0, 1.85501),
        (44.99, 11.0, 1.48915),
        (-246.24, 0.2, None),
        (93.88, 8.0, 1.50014),
        (-221.48, 0.2, None),  # 15
        (59.35, 7.0, 1.73234),
        (398.09, d17, None),
        (61.1, 1.0, 1.88814),
        (18.76, 3.8, None),
        (-63.98, 0.8, 1.80811),  # 20
        (82.33, 3.76, None),
        (-16.14, 0.8, 1.77621),
        (307.48, 3.2, 1.93306),
        (-28.88, d24, None),
        (-26.19, 0.9, 1.77621),  # 25
        (29.28, 3.7, 1.81265),
        (-786.13, d27, None),
        (0.0, 2.3, None),
        (-369.12, 3.88, 1.53532),
        (-34.18, 0.15, None),  # 30
        (95.17, 10.11, 1.57392),
        (-22.01, 1.5, 1.88814),
        (-57.56, 14.0, None),
        (63.62, 6.2, 1.50349),
        (-241.89, 0.15, None),  # 35
        (88.5, 6.9, 1.50349),
        (-68.21, 0.15, None),
        (-172.36, 1.75, 1.88814),
        (34.18, 9.4, 1.50229),
        (-52.47, 0.15, None),  # 40
        (-261.12, 1.6, 1.83932),
        (28.1, 8.7, 1.48915),
        (-64.42, 0.15, None),
        (31.76, 5.0, 1.51356),
        (0.0, 8.27, None),  # 45
        (0.0, 55.5, 1.51825),
        (0.0, d47, None),  # 47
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

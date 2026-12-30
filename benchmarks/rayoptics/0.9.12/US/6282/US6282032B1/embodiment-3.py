"""Zoom lens, 22 elements, 1 to 44 mm, f/1.7 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 23
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d15, d22, d41
    1: (0.34, 17.94, 0.33, 1.049162),
    2: (9.15, 7.31, 2.15, 1.047278),
    3: (12.24, 0.34, 6.03, 1.052334),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 0.0002248, 2.823e-06, -1.199e-07, -2.476e-08),
    21: (0.0, -6.46e-06, -2.133e-07, -8.35e-08, -1.853e-08),
}  # fmt: skip


def rows(d8, d15, d22, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (37.2898, 0.55, 1.72311),  # 1
        (17.6786, 0.0435, None),
        (17.4712, 2.1207, 1.43496),
        (-83.9289, 0.03, None),
        (18.8748, 1.7421, 1.43496),  # 5
        (-268.0807, 0.03, None),
        (13.4097, 1.3166, 1.49845),
        (29.9324, d8, None),
        (165.6239, 0.2, 1.82017),
        (5.6122, 0.5797, None),  # 10
        (-22.5184, 0.18, 1.77621),
        (5.8492, 0.6027, None),
        (-6.9878, 0.18, 1.82017),
        (4.7304, 0.792, 1.93306),
        (-76.1306, d15, None),  # 15
        (25.8174, 1.0708, 1.48915),
        (-8.1836, 0.0236, None),
        (15.214, 1.5529, 1.64254),
        (-5.6867, 0.197, 1.81264),
        (-14.3668, 0.0158, None),  # 20
        (11.073, 0.9104, 1.48915),
        (-29.9975, d22, None),
        (0.0, 0.3675, None),
        (-4.1807, 0.18, 1.79013),
        (4.3616, 0.4501, 1.81265),  # 25
        (16.4495, 0.4944, None),
        (-5.5526, 0.16, 1.73234),
        (4.6918, 1.1821, 1.59911),
        (-2.9814, 2.4, None),
        (63.7345, 0.7983, 1.48915),  # 30
        (-3.4322, 0.02, None),
        (-4.1568, 0.22, 1.79013),
        (3.6746, 0.6531, 1.50349),
        (-5.7622, 0.11, None),
        (-19.4539, 0.5937, 1.55099),  # 35
        (-2.6528, 0.22, 1.81265),
        (-6.0262, 0.02, None),
        (6.7418, 0.703, 1.51977),
        (-5.6512, 0.5, None),
        (0.0, 5.0, 1.51825),  # 40
        (0.0, d41, None),  # 41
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

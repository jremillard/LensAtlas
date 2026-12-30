"""Zoom lens, 25 elements, 14 to 616 mm, f/2.45 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 28
EPD = 0.7  # no value depends on it

POSITIONS = {  # d10, d17, d27, d46
    1: (5.46, 178.14, 3.3, 18.070522),
    2: (47.46, 131.08, 8.36, 18.065265),
    3: (95.46, 68.95, 22.49, 18.067145),
    4: (118.96, 21.77, 46.17, 18.076506),
    5: (124.46, 2.18, 60.26, 18.095913),
}

ASPHERES = {  # surface: K, A8
    26: (0.0, 5.99704e-14),
}  # fmt: skip


def rows(d10, d17, d27, d46):
    """Surfaces 1 to 46: radius (0 is flat), thickness, index."""
    return [
        (412.92, 5.5, 1.85649),  # 1
        (185.82, 0.25, None),
        (185.28, 19.08, 1.43985),
        (-3890.59, 9.93, None),
        (210.59, 14.55, 1.43985),  # 5
        (4882.3, 0.2, None),
        (189.41, 12.65, 1.4572),
        (849.12, 0.2, None),
        (184.77, 9.56, 1.49845),
        (450.59, d10, None),  # 10
        (1978.17, 2.0, 1.82017),
        (61.0, 4.3, None),
        (-244.81, 1.8, 1.77621),
        (49.97, 7.53, None),
        (-56.56, 1.8, 1.82017),  # 15
        (48.78, 7.71, 1.93306),
        (-227.11, d17, None),
        (1717.21, 6.39, 1.49845),
        (-106.26, 0.3, None),
        (200.29, 2.5, 1.65223),  # 20
        (72.78, 12.98, 1.59143),
        (-125.34, 0.2, None),
        (107.54, 13.87, 1.62032),
        (-71.24, 2.5, 1.85501),
        (-196.04, 0.2, None),  # 25
        (124.29, 3.5, 1.48915),
        (221.46, d27, None),
        (0.0, 2.89, None),
        (-54.75, 1.8, 1.79013),
        (37.11, 4.93, 1.81265),  # 30
        (202.88, 6.91, None),
        (-53.04, 1.6, 1.73234),
        (34.16, 7.84, 1.59911),
        (-35.88, 20.0, None),
        (365.53, 4.61, 1.48915),  # 35
        (-35.9, 0.2, None),
        (-61.03, 2.2, 1.79013),
        (34.15, 5.94, 1.50349),
        (-46.65, 1.1, None),
        (556.89, 4.36, 1.55099),  # 40
        (-46.17, 2.2, 1.81265),
        (-177.2, 0.2, None),
        (-2240.85, 2.7, 1.51977),
        (-64.85, 5.0, None),
        (0.0, 50.0, 1.51825),  # 45
        (0.0, d46, None),  # 46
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^2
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))

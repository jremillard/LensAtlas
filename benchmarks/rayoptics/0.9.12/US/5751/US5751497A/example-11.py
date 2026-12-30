"""Zoom lens, 24 elements, 10 to 440 mm, f/1.75 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 26
EPD = 0.5  # no value depends on it

POSITIONS = {  # d8, d15, d25, d44
    1: (4.53, 178.14, 3.3, 10.443394),
    2: (46.53, 131.08, 8.36, 10.440646),
    3: (94.53, 68.95, 22.49, 10.440539),
    4: (118.03, 21.77, 46.17, 10.43083),
    5: (123.53, 2.18, 60.26, 10.410383),
}

ASPHERES = {  # surface: K, A8
    24: (0.0, 5.997e-14),
}  # fmt: skip


def rows(d8, d15, d25, d44):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (397.2, 5.5, 1.72311),  # 1
        (182.95, 0.7, None),
        (181.76, 23.08, 1.43496),
        (-601.22, 0.3, None),
        (178.22, 18.3, 1.43496),  # 5
        (-4012.9, 0.3, None),
        (134.24, 11.61, 1.49845),
        (264.84, d8, None),
        (1978.17, 2.0, 1.82017),
        (61.0, 4.3, None),  # 10
        (-244.81, 1.8, 1.77621),
        (49.97, 7.53, None),
        (-56.56, 1.8, 1.82017),
        (48.78, 7.71, 1.93306),
        (-227.11, d15, None),  # 15
        (1717.21, 6.39, 1.49845),
        (-106.26, 0.3, None),
        (200.29, 2.5, 1.65223),
        (72.78, 12.98, 1.59143),
        (-125.34, 0.2, None),  # 20
        (107.54, 13.87, 1.62032),
        (-71.24, 2.5, 1.85501),
        (-196.04, 0.2, None),
        (124.29, 3.5, 1.48915),
        (221.46, d25, None),  # 25
        (0.0, 3.29, None),
        (-53.23, 1.8, 1.79013),
        (36.14, 4.09, 1.81265),
        (167.11, 5.57, None),
        (-34.3, 1.6, 1.73234),  # 30
        (34.37, 10.2, 1.59911),
        (-28.89, 24.0, None),
        (-471.13, 5.79, 1.48915),
        (-32.79, 0.2, None),
        (-53.92, 2.2, 1.79013),  # 35
        (36.97, 7.4, 1.50349),
        (-66.22, 1.1, None),
        (181.9, 6.62, 1.55099),
        (-30.85, 2.2, 1.81265),
        (-85.03, 0.2, None),  # 40
        (73.62, 5.14, 1.51977),
        (-67.93, 5.0, None),
        (0.0, 50.0, 1.51825),
        (0.0, d44, None),  # 44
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

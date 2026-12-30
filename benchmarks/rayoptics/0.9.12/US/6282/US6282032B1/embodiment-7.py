"""Zoom lens, 24 elements, 1 to 44 mm, f/1.75 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 26
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d15, d25, d44
    1: (0.31, 17.47, 0.33, 1.051779),
    2: (8.66, 7.16, 2.3, 1.046776),
    3: (11.48, 0.3, 6.34, 1.037415),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 0.0006087, 1.467e-05, -1.827e-07, 2.015e-08),
}  # fmt: skip


def rows(d8, d15, d25, d44):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (37.7306, 0.55, 1.72311),  # 1
        (17.7964, 0.0464, None),
        (17.6001, 2.2326, 1.43496),
        (-64.0388, 0.03, None),
        (17.455, 1.7977, 1.43496),  # 5
        (-4776.2793, 0.03, None),
        (12.9299, 1.3001, 1.49845),
        (29.3265, d8, None),
        (57.1775, 0.2, 1.82017),
        (5.0465, 0.7073, None),  # 10
        (-9.3967, 0.18, 1.77621),
        (7.4009, 0.4939, None),
        (-6.4079, 0.18, 1.82017),
        (5.4362, 0.5866, 1.93306),
        (-23.6964, d15, None),  # 15
        (62.7719, 0.5814, 1.50014),
        (-10.0563, 0.03, None),
        (17.2321, 0.25, 1.65223),
        (8.4806, 0.9016, 1.49845),
        (-14.4782, 0.02, None),  # 20
        (17.4955, 0.89, 1.4572),
        (-9.0888, 0.25, 1.85501),
        (-17.4327, 0.02, None),
        (30.0842, 0.7653, 1.48915),
        (-10.2082, d25, None),  # 25
        (0.0, 0.3003, None),
        (-5.6276, 0.18, 1.79013),
        (4.0682, 0.5255, 1.81265),
        (29.9636, 0.5552, None),
        (-4.1276, 0.16, 1.73234),  # 30
        (3.9188, 1.1252, 1.59911),
        (-3.1709, 2.4, None),
        (-42.9754, 0.7555, 1.48915),
        (-3.3839, 0.02, None),
        (-4.762, 0.22, 1.79013),  # 35
        (3.7898, 0.7084, 1.50349),
        (-5.799, 0.11, None),
        (-27.8346, 0.6393, 1.55099),
        (-2.4633, 0.22, 1.81265),
        (-6.0843, 0.02, None),  # 40
        (6.258, 0.6308, 1.51977),
        (-5.9488, 0.5, None),
        (0.0, 5.0, 1.51825),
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

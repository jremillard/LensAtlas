"""Zoom lens, 25 elements, 1 to 50 mm, f/1.75 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d15, d25, d45
    1: (0.27, 19.37, 0.33, 1.052277),
    2: (10.52, 7.3, 2.15, 1.052795),
    3: (13.88, 0.15, 5.94, 1.060912),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 0.0004466, 4.166e-06, 6.631e-07, -2.89e-08),
    24: (0.0, -2.876e-05, -3.022e-07, -2.319e-07, 6.13e-09),
}  # fmt: skip


def rows(d8, d15, d25, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (45.1143, 0.55, 1.72311),  # 1
        (20.8674, 0.1589, None),
        (20.5864, 3.2354, 1.43496),
        (-66.6973, 0.03, None),
        (22.3339, 2.0925, 1.43496),  # 5
        (430.2882, 0.03, None),
        (15.0782, 1.9079, 1.49845),
        (38.7938, d8, None),
        (33.3548, 0.2, 1.82017),
        (5.7436, 0.619, None),  # 10
        (-14.8253, 0.18, 1.77621),
        (5.4625, 0.8729, None),
        (-5.3937, 0.18, 1.82017),
        (5.7486, 0.9282, 1.93306),
        (-21.4529, d15, None),  # 15
        (211.8961, 0.8526, 1.50014),
        (-8.0328, 0.03, None),
        (14.5592, 0.25, 1.65223),
        (6.2661, 1.6752, 1.49845),
        (-15.1961, 0.02, None),  # 20
        (12.1178, 1.2133, 1.4572),
        (-12.7729, 0.25, 1.85501),
        (-29.2539, 0.02, None),
        (23.718, 0.974, 1.48915),
        (-11.5841, d25, None),  # 25
        (0.0, 0.2787, None),
        (-5.419, 0.18, 1.79013),
        (3.1625, 0.57, 1.81265),
        (13.9958, 0.5775, None),
        (-3.2033, 0.16, 1.73234),  # 30
        (3.8274, 1.3634, 1.59911),
        (-2.8825, 2.4, None),
        (18.3837, 0.2, 1.77621),
        (7.1717, 0.9324, 1.48915),
        (-3.2778, 0.02, None),  # 35
        (-4.1362, 0.2, 1.79013),
        (5.3049, 0.6558, 1.50349),
        (-4.615, 0.11, None),
        (-107.7625, 0.6628, 1.55099),
        (-2.7638, 0.2, 1.81265),  # 40
        (-6.5763, 0.02, None),
        (9.2058, 0.5358, 1.51977),
        (-7.4479, 0.5, None),
        (0.0, 5.0, 1.51825),
        (0.0, d45, None),  # 45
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

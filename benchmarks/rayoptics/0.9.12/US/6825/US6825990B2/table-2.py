"""Zoom lens, 25 elements, 1 to 18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.05  # no value depends on it

POSITIONS = {  # d11, d20, d23, d44
    1: (0.08, 7.16, 0.29, 1.020227),
    2: (2.94, 3.89, 0.71, 1.010431),
    3: (4.72, 1.82, 1.01, 1.005713),
    4: (6.59, 0.47, 0.48, 1.011264),
    5: (6.75, 0.61, 0.18, 1.000843),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    12: (8.589, -0.0003332, 0.003651, -0.0001912, -0.0006001, -9.353e-05, 0.0001193, 0.0002253, -6.848e-05, -7.33e-05, 2.671e-05),
}  # fmt: skip


def rows(d11, d20, d23, d44):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-28.9573, 0.24, 1.79025),  # 1
        (30.0203, 0.8515, None),
        (78.0457, 0.24, 1.81264),
        (13.977, 2.0645, 1.43985),
        (-20.9743, 0.02, None),  # 5
        (24.9264, 1.1292, 1.6052),
        (-39.714, 0.7266, None),
        (14.2826, 1.4278, 1.49845),
        (-36.6365, 0.02, None),
        (8.3007, 0.8977, 1.73234),  # 10
        (18.73, d11, None),
        (17.2263, 0.0933, 1.88815),
        (2.023, 0.7765, None),
        (-16.8024, 0.8726, 1.81643),
        (-1.8979, 0.0933, 1.82017),  # 15
        (5.0474, 0.1466, None),
        (3.2941, 0.7571, 1.57047),
        (-4.0079, 0.0787, None),
        (-3.1712, 0.0933, 1.88815),
        (-18.0496, d20, None),  # 20
        (-3.5834, 0.0933, 1.74678),
        (6.3668, 0.3733, 1.85504),
        (-97.86, d23, None),
        (0.0, 0.1733, None),
        (168.4641, 0.6109, 1.66152),  # 25
        (-4.4111, 0.02, None),
        (11.1625, 0.3447, 1.51977),
        (-1200.0, 0.02, None),
        (10.5857, 0.7931, 1.52458),
        (-3.9079, 0.24, 1.83945),  # 30
        (-21.0878, 3.3333, None),
        (10.2483, 0.7729, 1.51825),
        (-5.8053, 0.1364, None),
        (-9.2298, 0.24, 1.83945),
        (4.2865, 1.1027, 1.51825),  # 35
        (-7.7621, 0.3999, None),
        (10.0271, 0.8147, 1.48915),
        (-3.893, 0.24, 1.83932),
        (-25.1689, 0.0366, None),
        (7.0822, 0.6865, 1.51825),  # 40
        (-8.9491, 0.6, None),
        (0.0, 4.0, 1.60718),
        (0.0, 2.16, 1.51825),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

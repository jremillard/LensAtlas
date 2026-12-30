"""Zoom lens, 24 elements, 1 to 44 mm, f/1.7 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 26
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d15, d25, d44
    1: (0.49, 17.89, 0.33, 1.048597),
    2: (9.29, 7.27, 2.15, 1.045935),
    3: (12.39, 0.3, 6.03, 1.029475),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 5.058e-05, 4.272e-07, 2.699e-07, -2.559e-08),
}  # fmt: skip


def rows(d8, d15, d25, d44):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (37.017, 0.55, 1.72311),  # 1
        (17.9081, 0.0469, None),
        (17.7086, 2.1525, 1.43496),
        (-73.8246, 0.03, None),
        (17.9834, 1.6936, 1.43496),  # 5
        (-1848.4355, 0.03, None),
        (13.6803, 1.1611, 1.49845),
        (29.9938, d8, None),
        (206.4706, 0.2, 1.82017),
        (5.6194, 0.4929, None),  # 10
        (-20.0836, 0.18, 1.77621),
        (5.8527, 0.5921, None),
        (-7.0671, 0.18, 1.82017),
        (4.7059, 0.7606, 1.93306),
        (-74.1457, d15, None),  # 15
        (-328.6891, 0.6088, 1.50014),
        (-10.0506, 0.03, None),
        (18.1499, 0.25, 1.65223),
        (8.0299, 1.1317, 1.59143),
        (-16.0387, 0.02, None),  # 20
        (15.3942, 1.1394, 1.60548),
        (-7.8774, 0.25, 1.85501),
        (-21.0812, 0.02, None),
        (12.6384, 0.7219, 1.48915),
        (-51.1899, d25, None),  # 25
        (0.0, 0.3104, None),
        (-4.8435, 0.18, 1.79013),
        (3.6441, 0.4854, 1.81265),
        (14.412, 0.5859, None),
        (-4.1658, 0.16, 1.73234),  # 30
        (3.8093, 1.122, 1.59911),
        (-2.9854, 2.4, None),
        (57.6331, 0.7605, 1.48915),
        (-3.4501, 0.02, None),
        (-5.088, 0.22, 1.79013),  # 35
        (3.9587, 0.674, 1.50349),
        (-5.8431, 0.11, None),
        (-24.6798, 0.6293, 1.55099),
        (-2.6527, 0.22, 1.81265),
        (-6.4354, 0.02, None),  # 40
        (6.2443, 0.6634, 1.51977),
        (-7.0927, 0.5, None),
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

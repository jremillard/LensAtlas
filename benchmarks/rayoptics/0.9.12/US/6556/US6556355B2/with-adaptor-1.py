"""Zoom lens, 25 elements, 0.73 to 12.01 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.036  # no value depends on it

POSITIONS = {  # d7, d15, d18, d48
    1: (0.11, 5.76, 0.27, 0.0006986509),
    2: (3.86, 1.56, 0.71, 0.007272799),
    3: (5.55, 0.41, 0.17, 0.01221969),
}


def rows(d7, d15, d18, d48):
    """Surfaces 1 to 48: radius (0 is flat), thickness, index."""
    return [
        (-165.244, 0.26, 1.80517),  # 1
        (9.144, 1.4, 1.48749),
        (-19.89, 0.77, None),
        (11.027, 0.8, 1.61772),
        (-181.768, 0.01, None),  # 5
        (6.548, 0.7, 1.74319),
        (18.816, d7, None),
        (11.159, 0.09, 1.8348),
        (1.565, 0.52, None),
        (-12.614, 0.09, 1.80609),  # 10
        (3.204, 0.33, None),
        (2.523, 0.54, 1.84665),
        (-3.981, 0.03, None),
        (-3.272, 0.09, 1.834),
        (5.123, d15, None),  # 15
        (-2.746, 0.09, 1.79951),
        (3.029, 0.38, 1.84665),
        (-135.5, d18, None),
        (0.0, 0.35, None),
        (-15.533, 0.47, 1.51454),  # 20
        (-3.228, 0.01, None),
        (8.163, 0.51, 1.51454),
        (-8.163, 0.02, None),
        (5.067, 0.84, 1.48749),
        (-3.807, 0.22, 1.80609),  # 25
        (55.632, 1.04, None),
        (36.96, 0.5, 1.5168),
        (-5.178, 1.29, None),
        (3.349, 0.71, 1.53172),
        (-3.349, 0.14, 1.834),  # 30
        (2.622, 0.26, None),
        (6.254, 0.7, 1.48749),
        (-2.038, 0.14, 1.79951),
        (-7.276, 0.02, None),
        (7.59, 0.6, 1.51824),  # 35
        (-2.765, 0.37, None),
        (-5.592, 0.15, 1.64769),
        (6.863, 0.54, None),
        (-2.468, 0.33, 1.58913),
        (-2.615, 0.02, None),  # 40
        (-14.833, 0.5, 1.713),
        (-4.675, 0.55, None),
        (2.622, 0.5, 1.816),
        (2985.505, 0.3, None),
        (-90.958, 0.17, 1.75519),  # 45
        (5.834, 1.53, None),
        (0.0, 0.55, 1.5168),
        (0.0, d48, None),  # 48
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

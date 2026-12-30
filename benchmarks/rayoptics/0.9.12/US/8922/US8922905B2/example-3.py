"""Zoom projection lens, 18 elements, 10 to 19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.5  # no value depends on it

POSITIONS = {  # d6, d12, d16, d18, d40
    1: (2.4101, 22.828, 1.1254, 0.482, -0.000208),
    2: (8.2269, 15.6762, 0.3828, 2.5595, -0.026242),
    3: (10.4713, 12.2147, 0.2409, 3.9186, -0.052493),
}


def rows(d6, d12, d16, d18, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (187.2397, 0.6749, 1.74),  # 1
        (21.9752, 3.2043, None),
        (26.2266, 2.4756, 1.618),
        (693.8277, 0.0694, None),
        (30.3812, 2.3129, 1.61272),  # 5
        (-142.4831, d6, None),
        (30.1309, 1.6069, 1.60311),
        (11.1181, 1.8437, None),
        (-32.923, 0.4339, 1.58913),
        (11.2571, 0.8303, None),  # 10
        (12.6858, 1.1149, 1.80518),
        (23.9906, d12, None),
        (36.3611, 0.4178, 1.80518),
        (17.2154, 0.5894, None),
        (39.3246, 1.2113, 1.79952),  # 15
        (-58.9692, d16, None),
        (14.3403, 2.8922, 1.497),
        (-28.2078, d18, None),
        (-79.4285, 0.3374, 1.51742),
        (8.9377, 0.0482, None),  # 20
        (8.3521, 2.2495, 1.8061),
        (17.3995, 0.0484, None),
        (0.0, 8.3119, None),
        (-10.0055, 0.2571, 1.51742),
        (10.3646, 0.5626, None),  # 25
        (1329.8286, 1.5733, 1.713),
        (-26.2825, 0.1554, None),
        (-45.4821, 1.8823, 1.497),
        (-5.6319, 0.064, None),
        (-5.4781, 0.3535, 1.804),  # 30
        (-20.1459, 0.0482, None),
        (55.2539, 0.3535, 1.801),
        (15.3483, 0.0177, None),
        (15.5865, 2.307, 1.497),
        (-11.0668, 0.0483, None),  # 35
        (22.4055, 2.3476, 1.497),
        (-12.3193, 3.4692, None),
        (0.0, 18.72, 1.51633),
        (0.0, 0.4821, 1.50847),
        (0.0, d40, None),  # 40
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

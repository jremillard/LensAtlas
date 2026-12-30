"""Zoom projection lens, 17 elements, 10 to 20 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.5  # no value depends on it

POSITIONS = {  # d6, d12, d16, d18, d38
    1: (3.0907, 22.5705, 1.2228, 0.4818, -0.000458),
    2: (9.0744, 15.3762, 0.4707, 2.4443, -0.02511),
    3: (12.0916, 10.8374, 0.2404, 4.1963, -0.060473),
}


def rows(d6, d12, d16, d18, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (258.2896, 0.6749, 1.71736),  # 1
        (22.0847, 3.1883, None),
        (26.3944, 2.4328, 1.618),
        (675.5693, 0.0484, None),
        (32.2166, 2.3027, 1.58913),  # 5
        (-116.7746, d6, None),
        (32.3505, 1.6067, 1.62041),
        (11.4329, 1.8893, None),
        (-27.2818, 0.4177, 1.51633),
        (11.2819, 1.0293, None),  # 10
        (12.8889, 1.0451, 1.80518),
        (22.932, d12, None),
        (34.4945, 0.4177, 1.80518),
        (16.8108, 0.5868, None),
        (40.2763, 1.2209, 1.7859),  # 15
        (-53.5688, d16, None),
        (14.0663, 2.3713, 1.497),
        (-28.5189, d18, None),
        (-78.9052, 0.3374, 1.51742),
        (8.8124, 0.0482, None),  # 20
        (8.2458, 1.8802, 1.738),
        (20.2586, 0.0481, None),
        (0.0, 8.2394, None),
        (-10.9888, 0.2571, 1.51742),
        (10.7522, 0.6816, None),  # 25
        (173.3735, 3.374, 1.497),
        (-5.6231, 0.05, None),
        (-5.4848, 0.6427, 1.72),
        (-17.1468, 0.0482, None),
        (69.5238, 0.3535, 1.8061),  # 30
        (14.6004, 0.0095, None),
        (14.7771, 2.2005, 1.497),
        (-13.1125, 0.1607, None),
        (20.0189, 2.5524, 1.497),
        (-13.081, 3.4846, None),  # 35
        (0.0, 18.7177, 1.51633),
        (0.0, 0.482, 1.50847),
        (0.0, d38, None),  # 38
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

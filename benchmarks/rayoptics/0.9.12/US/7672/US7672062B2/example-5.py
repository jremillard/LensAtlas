"""Zoom projection lens, 15 elements, focal length 1 to 1.49, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d16, d18, d33
    1: (0.2217, 1.9763, 0.1971, 0.3679, -0.0001091969),
    2: (0.8851, 1.422, 0.2693, 0.1865, -9.68036e-05),
    3: (1.2881, 1.0495, 0.2876, 0.1378, -0.0001028316),
}


def rows(d6, d12, d16, d18, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (9.5756, 0.1479, 1.80518),  # 1
        (3.8294, 0.6755, None),
        (12.7237, 0.3868, 1.51633),
        (-40.4661, 0.0099, None),
        (3.5349, 0.733, 1.713),  # 5
        (-181.2686, d6, None),
        (3.3393, 0.0936, 1.497),
        (1.4274, 0.5457, None),
        (-7.5781, 0.0838, 1.497),
        (1.3799, 0.201, None),  # 10
        (1.4489, 0.2412, 1.804),
        (2.2745, d12, None),
        (-1.8532, 0.0559, 1.7725),
        (1.8532, 0.1969, None),
        (3.2894, 0.1584, 1.80518),  # 15
        (-3.2894, d16, None),
        (16.0738, 0.1271, 1.5168),
        (-4.8045, d18, None),
        (0.0, 1.1548, None),
        (-16.9852, 0.0953, 1.83481),  # 20
        (2.9268, 0.0815, None),
        (3.7685, 0.2815, 1.497),
        (-2.5788, 0.0099, None),
        (6.1265, 0.3556, 1.497),
        (-1.6502, 0.1027, None),  # 25
        (-1.6337, 0.0789, 1.64769),
        (-15.483, 0.0099, None),
        (8.8299, 0.2531, 1.497),
        (-3.5314, 0.0099, None),
        (3.9468, 0.2665, 1.497),  # 30
        (-5.0928, 0.6861, None),
        (0.0, 2.95, 1.51633),
        (0.0, d33, None),  # 33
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

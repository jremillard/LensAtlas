"""Zoom lens, 14 elements, 1 to 5.56 mm, f/1.6 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.0885, 1.5393, 0.2326, 1.145887),
    2: (1.5088, 0.2583, 0.0933, 1.145752),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (4.9254, 0.1102, 1.80518),  # 1
        (2.3897, 0.4934, 1.51633),
        (-10.2094, 0.0118, None),
        (2.1229, 0.362, 1.60311),
        (11.9548, d5, None),  # 5
        (5.5715, 0.063, 1.6968),
        (0.9186, 0.2718, None),
        (-1.1836, 0.063, 1.6968),
        (1.1841, 0.2282, 1.84666),
        (10.6858, d10, None),  # 10
        (-2.1737, 0.0787, 1.713),
        (-40.2737, d12, None),
        (9.2196, 0.3541, 1.6968),
        (-1.7134, 0.0787, None),
        (0.0, 0.1479, None),  # 15
        (3.4482, 0.2675, 1.51633),
        (-5.6826, 0.1841, None),
        (-1.5079, 0.0866, 1.84666),
        (-2.8542, 0.0118, None),
        (1.5567, 0.362, 1.60311),  # 20
        (-43.2099, 0.6372, None),
        (-5.5552, 0.063, 1.834),
        (1.3759, 0.1036, None),
        (4.4717, 0.3305, 1.51633),
        (-1.3545, 0.0118, None),  # 25
        (2.0246, 0.2203, 1.51742),
        (0.0, 0.3148, None),
        (0.0, 0.3148, 1.51633),
        (0.0, d29, None),  # 29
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
print(json.dumps(out))

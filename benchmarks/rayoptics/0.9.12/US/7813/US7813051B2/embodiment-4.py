"""Zoom lens, 20 elements, 25.75 to 340 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d22, d29, d35
    1: (1.5, 34.04, 10.06, 2.0, 39.16646),
    2: (52.65, 14.77, 5.17, 5.13, 65.864562),
    3: (86.83, 3.0, 1.86, 2.54, 77.047155),
}


def rows(d6, d14, d22, d29, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (150.196, 2.8, 1.834),  # 1
        (73.725, 0.1, None),
        (72.274, 10.5, 1.497),
        (-515.39, 0.2, None),
        (70.96, 8.0, 1.497),  # 5
        (282.274, d6, None),
        (43.695, 1.3, 1.804),
        (21.103, 4.1, None),
        (217.727, 1.2, 1.788),
        (20.948, 5.0, 1.72825),  # 10
        (85.392, 3.4, None),
        (-28.656, 1.2, 1.7725),
        (27.094, 3.4, 1.80518),
        (-518.861, d14, None),
        (29.598, 3.8, 1.60311),  # 15
        (-64.088, 0.1, None),
        (44.491, 3.7, 1.497),
        (-41.158, 1.2, 1.78472),
        (-381.981, 2.0, None),
        (-36.528, 1.2, 1.72342),  # 20
        (19.398, 5.0, 1.76182),
        (113.323, d22, None),
        (-851.956, 4.6, 1.51742),
        (-30.368, 0.1, None),
        (64.183, 2.7, 1.618),  # 25
        (-169.361, 0.1, None),
        (27.208, 5.2, 1.48749),
        (-24.991, 1.2, 1.801),
        (125.87, d29, None),
        (-85.123, 1.2, 1.804),  # 30
        (39.006, 2.0, None),
        (559.13, 1.2, 1.8061),
        (30.043, 0.1, None),
        (27.92, 5.0, 1.6727),
        (-48.992, d35, None),  # 35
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

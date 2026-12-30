"""Zoom lens, 10 elements, 9 to 27 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.45  # no value depends on it

POSITIONS = {  # d6, d10, d12, d29
    1: (0.719, 0.8, 15.063, 0.714851),
    2: (7.951, 1.683, 6.948, 0.714827),
    3: (13.624, 0.8, 2.158, 0.714747),
}


def rows(d6, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (56.4152, 1.2, 1.84666),  # 1
        (31.658, 0.16, None),
        (33.0169, 4.5, 1.6968),
        (1026.561, 0.15, None),
        (29.038, 3.6, 1.6968),  # 5
        (145.8291, d6, None),
        (45.6729, 0.9, 1.6968),
        (8.9724, 4.0, None),
        (-13.135, 0.9, 1.6968),
        (40.38, d10, None),  # 10
        (21.6314, 2.2, 1.84666),
        (-275.4637, d12, None),
        (0.0, 3.5, None),
        (17.7187, 7.375, 1.834),
        (-53.8381, 0.6, None),  # 15
        (-14.9212, 7.1201, 1.84666),
        (23.4647, 0.5, None),
        (65.1755, 3.8, 1.6968),
        (-16.8916, 0.15, None),
        (21.9062, 4.2, 1.6968),  # 20
        (-42.6375, 5.0, None),
        (0.0, 7.9, 1.51633),
        (0.0, 5.1, 1.54771),
        (0.0, 1.2, 1.51633),
        (0.0, 0.9, None),  # 25
        (0.0, 0.7, 1.51633),
        (0.0, 0.31, None),
        (0.0, 0.6, 1.48749),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

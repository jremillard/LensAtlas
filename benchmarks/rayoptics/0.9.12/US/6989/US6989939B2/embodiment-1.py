"""Zoom projector lens 15.3 to 18.2 mm F/2, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.77  # no value depends on it

POSITIONS = {  # d10, d17, d20, d24, d28
    1: (12.29, 1.0, 1.0, 2.15, 2.13),
    2: (4.55, 3.01, 7.55, 1.86, 1.6),
    3: (0.97, 4.08, 11.22, 1.21, 1.09),
}


def rows(d10, d17, d20, d24, d28):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (113.9, 3.811, 1.72),  # 1
        (-2324.594, 0.15, None),
        (51.859, 1.6, 1.6968),
        (23.124, 6.166, None),
        (2309.678, 1.6, 1.6968),  # 5
        (35.836, 6.493, None),
        (-36.287, 1.6, 1.6968),
        (107.216, 7.128, None),
        (-95.912, 4.56, 1.834),
        (-34.286, d10, None),  # 10
        (43.509, 5.088, 1.6398),
        (-1026.44, 22.982, None),
        (24.184, 1.7, 1.6516),
        (15.689, 20.56824, None),
        (0.0, 4.33424, None),  # 15
        (75.917, 4.468, 1.51633),
        (-27.394, d17, None),
        (-52.882, 1.5, 1.834),
        (29.124, 5.708, 1.51823),
        (-29.134, d20, None),  # 20
        (-28.832, 1.6, 1.834),
        (53.636, 0.15, None),
        (43.349, 5.158, 1.80518),
        (-43.359, d24, None),
        (-72.144, 1.6, 1.80518),  # 25
        (24.55, 11.452, 1.60311),
        (-24.56, 1.6, 1.80518),
        (-41.022, d28, None),
        (73.69, 5.234, 1.84666),
        (-73.68, 1.0, None),  # 30
        (0.0, 60.0, 1.744),
        (0.0, 6.0, 1.51633),
        (0.0, 10.16851, None),  # 33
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

"""Zoom lens, 15 elements, 36 to 131 mm, f/4.6 to 5.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d28, d30
    1: (1.928, 17.257, 1.0, 5.988679),
    2: (7.881, 8.266, 13.886, 6.008227),
    3: (16.596, 1.0, 29.268, 5.979521),
}


def rows(d5, d12, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (924.312, 2.0, 1.80518),  # 1
        (77.7283, 5.426, 1.60311),
        (-86.7767, 0.15, None),
        (30.0958, 3.2, 1.48749),
        (57.381, d5, None),  # 5
        (102.2763, 1.38, 1.7725),
        (32.4147, 2.7568, None),
        (-32.6678, 1.0, 1.8061),
        (30.7027, 1.2461, None),
        (35.0644, 4.2944, 1.80518),  # 10
        (-25.552, 1.0, 1.79952),
        (735.5813, d12, None),
        (0.0, 1.0, None),
        (29.4461, 4.1909, 1.618),
        (-56.908, 0.15, None),  # 15
        (46.8329, 2.5857, 1.48749),
        (-880.8594, 0.15, None),
        (26.2788, 3.4747, 1.48749),
        (-104.1886, 0.4296, None),
        (-47.8546, 1.0, 1.84666),  # 20
        (72.4424, 1.0, None),
        (0.0, 21.9943, 1.51633),
        (0.0, 1.01, None),
        (77.1194, 5.9868, 1.5927),
        (-15.8724, 1.04, 1.804),  # 25
        (-89.3567, 4.4462, None),
        (-14.0563, 2.0305, 1.79952),
        (-41.5516, d28, None),
        (198.9021, 5.8747, 1.48749),
        (-64.1801, d30, None),  # 30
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

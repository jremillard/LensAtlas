"""Zoom lens, 16 elements, 29 to 101.3 mm, f/4.39 to 5.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d23, d29
    1: (2.0, 13.51, 11.52, 42.562739),
    2: (10.87, 6.31, 8.3, 59.493721),
    3: (22.39, 1.45, 7.12, 64.885505),
}


def rows(d5, d13, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (83.702, 1.5, 1.84666),  # 1
        (41.079, 8.4, 1.603112),
        (359.634, 0.15, None),
        (38.654, 6.4, 1.719995),
        (150.065, d5, None),  # 5
        (64.696, 1.2, 1.834807),
        (12.027, 5.0, None),
        (-37.123, 1.0, 1.804),
        (28.835, 0.2, None),
        (21.702, 3.1, 1.84666),  # 10
        (-39.022, 0.6, None),
        (-22.58, 1.0, 1.804),
        (-120.841, d13, None),
        (0.0, 0.15, None),
        (37.553, 0.9, 1.805181),  # 15
        (25.97, 3.0, 1.6393),
        (-45.144, 0.2, None),
        (41.663, 3.3, 1.570989),
        (-14.86, 0.9, 1.84666),
        (-38.349, 1.5, None),  # 20
        (-42.901, 2.2, 1.84666),
        (-13.652, 0.9, 1.749497),
        (91.409, d23, None),
        (-133.59, 3.8, 1.48749),
        (-21.523, 0.2, None),  # 25
        (107.117, 3.8, 1.48749),
        (-42.147, 2.6, None),
        (-19.781, 1.4, 1.84666),
        (-33.679, d29, None),  # 29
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

"""Zoom lens, 12 elements, 72.4 to 48.3 mm, f/2.97 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d15, d24
    1: (4.0, 35.491, 9.0, 12.746883),
    2: (17.191, 17.33, 17.0, 12.719251),
    3: (32.988, 2.5, 23.0, 12.701239),
}


def rows(d6, d10, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (99.982, 3.0, 1.67),  # 1
        (39.202, 10.0, None),
        (641.149, 2.5, 1.6709),
        (62.726, 0.1, None),
        (47.393, 8.0, 1.6815),  # 5
        (228.628, d6, None),
        (90.814, 6.0, 1.618),
        (-45.723, 1.0, None),
        (-41.104, 2.0, 1.84666),
        (-66.311, d10, None),  # 10
        (50.037, 9.0, 1.71736),
        (-80.09, 2.0, 1.58144),
        (54.822, 8.0, None),
        (-90.855, 3.0, 1.71736),
        (59.803, d15, None),  # 15
        (-251.215, 3.0, 1.80518),
        (126.603, 14.0, 1.62041),
        (-53.298, 0.1, None),
        (105.096, 8.0, 1.62041),
        (-357.06, 0.1, None),  # 20
        (62.865, 8.0, 1.62041),
        (131.911, 5.0, None),
        (0.0, 40.0, 1.5168),
        (0.0, d24, None),  # 24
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

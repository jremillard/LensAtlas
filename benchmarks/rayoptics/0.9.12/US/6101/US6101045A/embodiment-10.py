"""Zoom lens, 13 elements, 103.03 to 388.09 mm, f/4.6 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11, d15, d18, d23
    1: (2.245, 47.968, 4.38, 41.28, 34.679002),
    2: (45.672, 31.949, 20.398, 26.877, 49.084065),
    3: (74.54, 11.93, 40.417, 1.567, 74.399887),
}


def rows(d7, d11, d15, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (155.811, 2.746, 1.7985),  # 1
        (94.669, 7.25, 1.51112),
        (-307.341, 0.2, None),
        (120.327, 4.983, 1.48749),
        (447.173, 4.0, None),  # 5
        (-279.735, 2.0, 1.744),
        (-301.315, d7, None),
        (-108.961, 1.423, 1.805),
        (30.251, 2.415, None),
        (36.409, 3.592, 1.78472),  # 10
        (628.504, d11, None),
        (-124.983, 1.593, 1.84666),
        (357.276, 2.574, None),
        (225.977, 5.289, 1.61772),
        (-42.26, d15, None),  # 15
        (50.844, 8.0, 1.5168),
        (-40.778, 1.371, 1.834),
        (-120.316, d18, None),
        (2689.329, 1.169, 1.805),
        (37.244, 2.0, None),  # 20
        (203.245, 1.097, 1.7725),
        (28.531, 3.207, 1.75),
        (155.833, d23, None),  # 23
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

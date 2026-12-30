"""Video lens, 12 elements, 9.2 to 52.413 mm, f/1.45 to 1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d16, d21, d23
    1: (1.0, 23.67, 13.477, 2.043, 5.507048),
    2: (16.122, 8.548, 10.204, 5.317, 5.465032),
    3: (21.184, 3.486, 12.16, 3.36, 5.462793),
}


def rows(d5, d10, d16, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (58.323, 1.2, 1.80518),  # 1
        (29.049, 5.8, 1.58913),
        (-98.742, 0.2, None),
        (22.618, 2.9, 1.58913),
        (38.228, d5, None),  # 5
        (38.228, 0.9, 1.58913),
        (9.204, 4.6, None),
        (-13.029, 0.9, 1.67003),
        (11.866, 3.0, 1.80518),
        (460.189, d10, None),  # 10
        (72.97, 2.0, 1.744),
        (-72.97, 0.2, None),
        (40.893, 2.8, 1.744),
        (-40.893, 0.4, None),
        (-26.988, 0.9, 1.80518),  # 15
        (-99.444, d16, None),
        (65.877, 0.9, 1.80518),
        (12.754, 4.1, 1.6779),
        (-41.776, 0.2, None),
        (23.911, 1.9, 1.70154),  # 20
        (145.361, d21, None),
        (0.0, 8.0, None),
        (0.0, d23, None),  # 23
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

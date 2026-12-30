"""Zoom lens, 9 elements, 36 to 68.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (43.7, 46.265021),
    2: (19.49, 55.284522),
    3: (2.67, 67.210877),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (114.159, 1.98, 1.834),  # 1
        (31.314, 4.83, None),
        (102.955, 1.88, 1.834),
        (38.625, 3.63, None),
        (37.912, 6.0, 1.80518),  # 5
        (159.482, d6, None),
        (63.307, 6.53, 1.7725),
        (-41.316, 1.38, 1.84666),
        (-80.814, 0.1, None),
        (29.594, 3.27, 1.7725),  # 10
        (70.387, 2.49, None),
        (-90.022, 8.02, 1.51633),
        (-68.087, 1.1, 1.6727),
        (24.009, 3.99, None),
        (-161.069, 2.94, 1.6223),  # 15
        (-28.871, d16, None),  # 16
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

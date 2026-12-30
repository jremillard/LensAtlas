"""Zoom lens, 8 elements, 36 to 68 mm, f/3.95 to 7.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (8.3, 10.920207),
    2: (5.45, 22.163313),
    3: (3.5, 36.683494),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (13.604, 2.07, 1.54072),  # 1
        (18.349, 1.73, None),
        (-15.305, 0.8, 1.7725),
        (-63.272, 3.48, None),
        (29.483, 0.8, 1.84666),  # 5
        (9.73, 3.14, 1.5927),
        (-35.517, 0.2, None),
        (23.645, 2.84, 1.5168),
        (-19.913, d9, None),
        (751.802, 3.6, 1.8061),  # 10
        (-12.21, 0.2, None),
        (-12.558, 1.2, 1.7725),
        (80.248, 3.71, None),
        (-10.051, 1.3, 1.834),
        (-32.232, d15, None),  # 15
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

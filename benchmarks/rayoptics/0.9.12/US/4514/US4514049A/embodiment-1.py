"""Zoom lens for a copying machine, 6 elements, 324.41 to 344.06 mm, f/11.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d7, d9, d13
    1: (8.339, 6.911, 6.911, 8.339, 748.5048),
    2: (7.0, 8.25, 8.25, 7.0, 630.5109),
    3: (7.418, 7.832, 7.832, 7.418, 564.1141),
    4: (9.643, 5.607, 5.607, 9.643, 466.5219),
}


def rows(d4, d6, d7, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (105.528, 10.705, 1.60311),  # 1
        (166.711, 22.78, None),
        (-140.256, 3.461, 1.60342),
        (214.249, d4, None),
        (-843.0, 8.2, 1.785),  # 5
        (-114.097, d6, None),
        (0.0, d7, None),
        (114.097, 8.2, 1.785),
        (843.0, d9, None),
        (-214.249, 3.461, 1.60342),  # 10
        (140.256, 22.78, None),
        (-166.711, 10.705, 1.60311),
        (-105.528, d13, None),  # 13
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))

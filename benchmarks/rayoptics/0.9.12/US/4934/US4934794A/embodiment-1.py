"""Projection zoom lens for microfilm, 62 to 88 mm, 8 lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (2.0, 2.5, 65.34),
    2: (13.612, 7.274, 48.95),
    3: (22.343, 14.528, 32.969),
}


def rows(d4, d13, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (81.775, 1.63, 1.7859),  # 1
        (28.711, 5.71, None),
        (29.958, 2.59, 1.80518),
        (44.098, d4, None),
        (42.526, 3.0, 1.62041),  # 5
        (408.909, 0.2, None),
        (26.341, 4.0, 1.62041),
        (181.496, 2.84, None),
        (-104.409, 6.42, 1.71736),
        (21.83, 5.92, None),  # 10
        (0.0, 1.5, None),
        (79.259, 4.4, 1.713),
        (-43.437, d13, None),
        (-80.793, 3.14, 1.7552),
        (-37.315, 4.22, None),  # 15
        (-32.134, 2.12, 1.72342),
        (-290.703, d17, None),
        (0.0, 3.0, 1.5168),
        (0.0, 0.0, None),  # 19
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
out["f_group1"] = None  # this program cannot calculate it
out["f_group2"] = None  # this program cannot calculate it
out["f_group3"] = None  # this program cannot calculate it
print(json.dumps(out))

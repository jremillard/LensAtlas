"""Zoom lens, 5 elements, 19 to 37.04 mm, f/8 to 11.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.96  # no value depends on it

POSITIONS = {  # d4, d10
    1: (10.92, 10.15911),
    2: (5.871, 14.8457),
    3: (2.236, 21.42234),
}


def rows(d4, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (42.1746, 1.5, 1.62),  # 1
        (8.14434, 3.875, None),
        (8.4413, 1.732, 1.603),
        (10.3567, d4, None),
        (0.0, 1.0, None),  # 5
        (9.69994, 4.758, 1.487),
        (-5.33844, 1.191, 1.724),
        (-10.8065, 13.014, None),
        (-6.32998, 1.2, 1.62),
        (-12.3027, d10, None),  # 10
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

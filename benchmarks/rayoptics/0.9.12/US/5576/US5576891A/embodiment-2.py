"""Zoom lens, 7 elements, 39.165 to 102.049 mm, f/4.6 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (16.54, 7.517041),
    2: (7.87, 32.352236),
    3: (2.5, 72.432947),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (20.431, 2.05, 1.8061),  # 1
        (38.579, 2.43, None),
        (-16.314, 1.5, 1.883),
        (21.365, 0.12, None),
        (22.259, 5.0, 1.56883),  # 5
        (-14.896, 0.98, None),
        (35.352, 3.42, 1.48749),
        (-23.437, 0.5, None),
        (0.0, d9, None),
        (-59.076, 3.26, 1.834),  # 10
        (-18.91, 1.67, None),
        (-17.007, 1.5, 1.835),
        (-297.004, 3.72, None),
        (-16.04, 1.5, 1.48749),
        (-42.194, d15, None),  # 15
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

"""Zoom lens, 6 elements, 13.3 to 25.5 mm, f/2.86 to 3.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.67  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (21.246, 0.01, 9.919685),
    2: (12.855, 2.607, 9.920151),
    3: (2.8, 8.575, 9.919839),
}


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (51.293, 1.6, 1.713),  # 1
        (10.94, 4.0, None),
        (11.659, 2.6, 1.80518),
        (13.404, d4, None),
        (0.0, 1.0, None),  # 5
        (12.289, 3.2, 1.781),
        (-27.792, 2.0, None),
        (-12.228, 3.7, 1.7552),
        (11.756, 1.2, None),
        (24.831, 3.7, 1.7725),  # 10
        (-15.078, d11, None),
        (0.0, 15.168, 1.5168),
        (0.0, d13, None),  # 13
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

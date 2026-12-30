"""Zoom lens, 12 elements, 0.59 to 1.638 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.03  # no value depends on it

POSITIONS = {  # d6, d11, d13, d24
    1: (0.043, 1.059, 0.578, 0.6910992),
    2: (0.581, 0.752, 0.348, 0.6911984),
    3: (0.904, 0.198, 0.578, 0.6916203),
}


def rows(d6, d11, d13, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (6.395, 0.106, 1.805),  # 1
        (1.949, 0.143, None),
        (2.542, 0.304, 1.603),
        (-13.652, 0.006, None),
        (1.699, 0.36, 1.651),  # 5
        (-70.246, d6, None),
        (-31.045, 0.059, 1.713),
        (0.859, 0.165, None),
        (-3.415, 0.056, 1.643),
        (0.897, 0.149, 1.847),  # 10
        (2.395, d11, None),
        (2.132, 0.137, 1.62),
        (0.0, d13, None),
        (0.0, 0.155, None),
        (1.447, 0.186, 1.62),  # 15
        (-5.554, 0.006, None),
        (1.005, 0.146, 1.62),
        (2.528, 0.205, None),
        (-1.277, 0.233, 1.847),
        (0.987, 0.168, None),  # 20
        (4.244, 0.174, 1.713),
        (-0.852, 0.006, None),
        (0.83, 0.124, 1.67),
        (2.485, d24, None),  # 24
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
out["f_II"] = None  # this program cannot calculate it
print(json.dumps(out))

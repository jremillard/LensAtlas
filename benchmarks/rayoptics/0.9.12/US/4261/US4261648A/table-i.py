"""Zoom lens, 12 elements, 0.591 to 1.632 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.03  # no value depends on it

POSITIONS = {  # d6, d11, d13, d24
    1: (0.05, 1.031, 0.581, 0.6833451),
    2: (0.588, 0.725, 0.348, 0.6836148),
    3: (0.911, 0.179, 0.572, 0.6839077),
}


def rows(d6, d11, d13, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (6.386, 0.106, 1.805),  # 1
        (1.994, 0.143, None),
        (2.704, 0.305, 1.603),
        (-13.757, 0.006, None),
        (1.724, 0.373, 1.658),  # 5
        (-42.46, d6, None),
        (-72.759, 0.059, 1.713),
        (0.821, 0.165, None),
        (-2.395, 0.056, 1.589),
        (0.914, 0.149, 1.805),  # 10
        (2.836, d11, None),
        (2.091, 0.137, 1.517),
        (-11.609, d13, None),
        (0.0, 0.28, None),
        (1.027, 0.211, 1.62),  # 15
        (-10.449, 0.006, None),
        (0.812, 0.137, 1.624),
        (1.684, 0.137, None),
        (-1.534, 0.14, 1.847),
        (0.773, 0.211, None),  # 20
        (-56.811, 0.165, 1.713),
        (-0.786, 0.006, None),
        (0.855, 0.118, 1.717),
        (2.356, d24, None),  # 24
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

"""Zoom lens, 12 elements, 0.59 to 1.637 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.03  # no value depends on it

POSITIONS = {  # d6, d11, d13, d24
    1: (0.046, 1.055, 0.578, 0.6912819),
    2: (0.584, 0.748, 0.348, 0.6914773),
    3: (0.907, 0.194, 0.578, 0.6922968),
}


def rows(d6, d11, d13, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (6.397, 0.106, 1.805),  # 1
        (1.968, 0.143, None),
        (2.585, 0.304, 1.603),
        (-13.656, 0.006, None),
        (1.7, 0.36, 1.651),  # 5
        (-70.268, d6, None),
        (0.0, 0.059, 1.713),
        (0.836, 0.165, None),
        (-2.795, 0.056, 1.643),
        (0.897, 0.149, 1.847),  # 10
        (2.697, d11, None),
        (2.132, 0.137, 1.62),
        (0.0, d13, None),
        (0.0, 0.155, None),
        (1.39, 0.186, 1.62),  # 15
        (-13.812, 0.006, None),
        (0.923, 0.146, 1.62),
        (2.2, 0.205, None),
        (-1.48, 0.233, 1.847),
        (0.967, 0.168, None),  # 20
        (5.158, 0.174, 1.713),
        (-0.923, 0.006, None),
        (0.886, 0.124, 1.67),
        (5.172, d24, None),  # 24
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

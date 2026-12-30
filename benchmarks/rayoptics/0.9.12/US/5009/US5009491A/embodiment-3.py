"""Zoom lens, 10 elements, 9.2 to 17.8 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (18.468, 1.418, 0.09733294),
    2: (8.989, 6.315, 0.09741656),
    3: (2.8, 12.5, 0.09787915),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-169.427, 1.0, 1.5168),  # 1
        (11.748, 1.7, 1.80518),
        (14.625, d3, None),
        (-101.659, 1.0, 1.80518),
        (42.927, 3.0, 1.5168),  # 5
        (-19.991, 0.1, None),
        (15.56, 3.2, 1.5168),
        (-103.409, d8, None),
        (0.0, 1.4, None),
        (7.424, 2.1, 1.717),  # 10
        (13.882, 1.0, None),
        (1700.275, 1.8, 1.7552),
        (6.579, 2.1, None),
        (-111.629, 2.1, 1.67),
        (-12.356, 0.1, None),  # 15
        (10.914, 1.9, 1.67),
        (45.488, 1.0, None),
        (0.0, 8.5, 1.45851),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

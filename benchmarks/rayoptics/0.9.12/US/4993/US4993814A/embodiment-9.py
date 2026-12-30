"""Zoom lens, 7 elements, 12.3 to 29.4 mm, f/3 to 4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.61  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (31.505, 0.01, 13.11836),
    2: (17.243, 4.093, 13.11716),
    3: (1.5, 14.864, 13.11505),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (30.864, 1.6, 1.713),  # 1
        (12.249, 4.0, None),
        (-96.64, 1.6, 1.713),
        (20.111, 1.2, None),
        (18.159, 3.6, 1.683),  # 5
        (781.164, d6, None),
        (13.035, 4.0, 1.691),
        (-46.363, 1.6, None),
        (0.0, 2.4, None),
        (-11.8, 3.9, 1.7552),  # 10
        (11.714, 1.2, None),
        (20.092, 4.1, 1.781),
        (-14.125, d13, None),
        (0.0, 15.168, 1.5168),
        (0.0, d15, None),  # 15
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

"""Compact zoom lens for 35 mm film, f = 39 to 53 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8, d10
    1: (6.318, 1.539, 15.357, 10.333),
    2: (2.203, 1.539, 14.165, 20.033),
    3: (4.608, 1.539, 14.759, 14.022),
}


def rows(d2, d4, d8, d10):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-25.3, 1.3, 1.71615),  # 1
        (0.0, d2, None),
        (-174.28, 2.6, 1.48914),
        (-21.22, d4, None),
        (14.62, 3.5, 1.6425),  # 5
        (-23.77, 1.0, 1.8393),
        (137.5, 3.06, None),
        (0.0, d8, None),
        (-8.285, 1.6, 1.48914),
        (-13.377, d10, None),  # 10
        (0.0, 6.9, None),  # 11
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

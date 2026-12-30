"""Zoom lens, 7 elements, 12.2 to 29.7 mm, f/2.8 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.61  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (28.776, 0.01, 11.90238),
    2: (15.705, 3.721, 11.90255),
    3: (1.5, 13.54, 11.90176),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (27.577, 1.6, 1.713),  # 1
        (12.957, 4.1, None),
        (510.921, 1.6, 1.713),
        (20.693, 1.3, None),
        (17.231, 3.5, 1.683),  # 5
        (42.614, d6, None),
        (12.103, 4.1, 1.6975),
        (-38.773, 1.9, None),
        (-14.096, 3.1, 1.7569),
        (11.953, 1.1, None),  # 10
        (23.615, 3.6, 1.7725),
        (-14.777, 0.9, None),
        (0.0, d13, None),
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

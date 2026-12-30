"""Zoom lens, 11 elements, 67 to 194 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d20
    1: (1.8162, 40.534, 38.597551),
    2: (25.343, 26.713, 38.598651),
    3: (39.163, 3.187, 38.601848),
}


def rows(d5, d10, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (331.205, 5.0, 1.48749),  # 1
        (-152.983, 0.12, None),
        (74.861, 7.2, 1.48749),
        (-126.858, 2.45, 1.78472),
        (-738.749, d5, None),  # 5
        (838.724, 1.45, 1.8061),
        (37.634, 4.0, None),
        (-39.9, 1.45, 1.72),
        (39.504, 3.7, 1.84666),
        (-154.122, d10, None),  # 10
        (48.32, 4.2, 1.617),
        (-98.09, 0.44, None),
        (41.795, 5.08, 1.6228),
        (174.102, 1.58, None),
        (-107.717, 3.32, 1.92286),  # 15
        (314.89, 48.93, None),
        (-18.624, 2.5, 1.8061),
        (-36.97, 0.15, None),
        (117.017, 5.0, 1.58267),
        (-48.869, d20, None),  # 20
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

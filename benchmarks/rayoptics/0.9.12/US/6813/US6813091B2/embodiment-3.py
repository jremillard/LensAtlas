"""Zoom lens, 8 elements, 1 to 2 mm, f/3.5 to 4.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d15, d17, d19
    1: (1.24, 0.61, 0.66, 0.132),
    2: (0.71, 1.28, 0.52, 0.140046),
    3: (0.13, 1.52, 0.87, 0.140269),
}


def rows(d8, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (71.428, 0.15, 1.712995),  # 1
        (-5.844, 0.03, None),
        (3.723, 0.08, 1.719995),
        (0.685, 0.21, None),
        (-9.539, 0.07, 1.517417),  # 5
        (2.897, 0.03, None),
        (0.991, 0.19, 1.84666),
        (1.762, d8, None),
        (0.0, 0.01, None),
        (0.974, 0.29, 1.882997),  # 10
        (-1.815, 0.02, None),
        (-1.225, 0.26, 1.761821),
        (0.82, 0.07, None),
        (2.229, 0.29, 1.712995),
        (-1.672, d15, None),  # 15
        (3.307, 0.19, 1.696797),
        (-10.0, d17, None),
        (0.0, 0.31, 1.51633),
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

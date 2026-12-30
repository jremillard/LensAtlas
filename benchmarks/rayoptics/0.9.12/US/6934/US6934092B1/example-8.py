"""Zoom lens, 8 elements, 1 to 2.93 mm, f/2.85 to 5.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d9, d17, d19
    1: (2.98, 1.63, 0.53, 0.337598),
    2: (0.87, 0.77, 1.25, 0.337559),
    3: (0.45, 0.18, 1.97, 0.33681),
}


def rows(d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (52.653, 0.4, 1.84666),  # 1
        (-15.662, 0.08, None),
        (7.326, 0.26, 1.772499),
        (1.845, 0.31, None),
        (3.025, 0.21, 1.693501),  # 5
        (1.319, 0.42, None),
        (1.521, 0.4, 1.625882),
        (2.364, d8, None),
        (0.0, d9, None),
        (2.473, 0.48, 1.583126),  # 10
        (-4.671, 0.05, None),
        (1.189, 0.48, 1.658441),
        (2.602, 0.19, None),
        (-9.676, 0.26, 1.84666),
        (0.993, 0.15, None),  # 15
        (2.436, 0.4, 1.834),
        (-3.761, d17, None),
        (0.0, 0.82, 1.51633),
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

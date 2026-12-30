"""Zoom lens, 7 elements, 1 to 2 mm, f/3.26 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (1.44, 0.37, 0.57, 0.127982),
    2: (0.91, 1.1, 0.37, 0.130547),
    3: (0.33, 1.87, 0.18, 0.132251),
}


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (2.064, 0.1, 1.603112),  # 1
        (1.126, 0.31, None),
        (11.174, 0.08, 1.48749),
        (1.088, 0.19, None),
        (1.042, 0.21, 1.834),  # 5
        (1.502, d6, None),
        (0.0, 0.12, None),
        (1.03, 0.64, 1.882997),
        (-2.658, 0.08, None),
        (-0.921, 0.15, 1.84666),  # 10
        (1.216, 0.11, None),
        (-10.234, 0.19, 1.834807),
        (-0.994, d13, None),
        (8.57, 0.26, 1.696797),
        (-2.016, d15, None),  # 15
        (0.0, 0.37, 1.51633),
        (0.0, d17, None),  # 17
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

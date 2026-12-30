"""Zoom lens, 9 elements, 4.8 to 13 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d19
    1: (1.462, 9.322, 4.506, 1.0, 7.720944),
    2: (6.682, 4.102, 2.71, 2.795, 7.701394),
    3: (9.239, 1.545, 1.398, 4.108, 7.668562),
}


def rows(d6, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (42.379, 0.974, 1.81263),  # 1
        (18.742, 1.841, None),
        (45.699, 3.285, 1.62555),
        (-59.599, 0.2, None),
        (16.723, 2.856, 1.77621),  # 5
        (52.095, d6, None),
        (31.91, 0.689, 1.8393),
        (4.831, 2.341, None),
        (-11.559, 0.731, 1.71615),
        (8.628, 2.49, 1.85505),  # 10
        (-35.0127, d11, None),
        (0.0, 1.68, None),
        (31.521, 2.107, 1.71615),
        (-37.07, d14, None),
        (11.001, 1.105, 1.85505),  # 15
        (4.875, 3.638, 1.62555),
        (-12.496, d17, None),
        (0.0, 4.21, 1.51872),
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

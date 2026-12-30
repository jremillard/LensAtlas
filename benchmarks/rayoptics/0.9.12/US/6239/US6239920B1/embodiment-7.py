"""Zoom lens, 9 elements, 4.8 to 13 mm, f/4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d19
    1: (1.454, 9.31, 4.498, 1.008, 7.67609),
    2: (6.885, 3.879, 2.608, 2.898, 7.621455),
    3: (9.51, 1.254, 1.159, 4.347, 7.531602),
}


def rows(d6, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (42.77, 0.9663, 1.81263),  # 1
        (18.467, 1.837, None),
        (45.315, 3.279, 1.62555),
        (-55.459, 0.2, None),
        (16.936, 2.847, 1.77621),  # 5
        (47.878, d6, None),
        (30.068, 0.682, 1.8393),
        (4.87, 2.345, None),
        (-11.364, 0.733, 1.71615),
        (8.444, 2.486, 1.85505),  # 10
        (-32.46, d11, None),
        (0.0, 1.68, None),
        (34.147, 2.1, 1.71615),
        (-33.992, d14, None),
        (11.089, 1.107, 1.85505),  # 15
        (4.889, 3.634, 1.62555),
        (-12.453, d17, None),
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

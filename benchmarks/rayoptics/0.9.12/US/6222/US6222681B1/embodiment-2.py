"""Zoom lens, 9 elements, 4.8 to 13 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d19
    1: (1.491, 9.341, 4.506, 1.0, 5.536925),
    2: (6.776, 4.056, 2.696, 2.81, 5.536576),
    3: (9.429, 1.403, 1.544, 3.961, 5.536908),
}


def rows(d6, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (38.156, 0.991, 1.81263),  # 1
        (19.061, 1.843, None),
        (45.212, 3.293, 1.62555),
        (-72.972, 0.2, None),
        (16.27, 2.879, 1.77621),  # 5
        (48.45, d6, None),
        (33.344, 0.711, 1.8393),
        (4.743, 2.339, None),
        (-12.099, 0.722, 1.71615),
        (9.023, 2.49, 1.85505),  # 10
        (-37.107, d11, None),
        (0.0, 1.68, None),
        (22.381, 2.118, 1.71615),
        (-20.903, d14, None),
        (11.707, 1.099, 1.85505),  # 15
        (4.936, 3.646, 1.62555),
        (-15.735, d17, None),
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

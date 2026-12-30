"""Zoom lens for a microfilm projector, 113.8 to 79.8 mm, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15, d17
    1: (2.043, 2.494, 92.766, 0.179943),
    2: (21.483, 15.467, 60.354, 0.190203),
    3: (33.754, 30.718, 32.832, 0.170166),
}


def rows(d4, d11, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (48.179, 2.2, 1.834),  # 1
        (29.867, 4.39, None),
        (29.577, 3.5, 1.7552),
        (39.156, d4, None),
        (29.022, 4.0, 1.6968),  # 5
        (338.915, 2.41, None),
        (-54.049, 6.79, 1.64769),
        (29.959, 2.0, None),
        (0.0, 1.5, None),
        (81.06, 4.95, 1.6968),  # 10
        (-39.251, d11, None),
        (-50.249, 4.24, 1.74077),
        (-36.674, 7.41, None),
        (-34.029, 2.87, 1.56732),
        (-137.546, d15, None),  # 15
        (0.0, 3.0, 1.5168),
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

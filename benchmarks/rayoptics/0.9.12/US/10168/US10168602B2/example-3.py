"""Projection zoom lens, 20 elements, 26.319 to 39.244 mm, f/2.336 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d18, d20, d25, d37
    1: (23.933, 36.028, 3.551, 26.498, 2.0),
    2: (27.077, 13.544, 20.591, 14.428, 16.371),
    3: (18.926, 4.819, 34.91, 3.674, 29.681),
}


def rows(d14, d18, d20, d25, d37):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (144.186, 3.8, 1.63854),  # 1
        (39.427, 10.663, None),
        (-244.703, 2.5, 1.497),
        (70.3, 11.139, None),
        (-89.64, 3.4, 1.497),  # 5
        (168.419, 1.803, None),
        (74.728, 12.656, 1.54072),
        (-64.714, 4.009, None),
        (-56.871, 3.5, 1.56883),
        (-145.515, 7.896, None),  # 10
        (-167.658, 3.6, 1.7552),
        (110.667, 3.486, None),
        (166.833, 9.659, 1.83481),
        (-98.379, d14, None),
        (-280.303, 3.8, 1.58144),  # 15
        (76.68, 3.792, None),
        (109.197, 6.313, 1.90366),
        (911.781, d18, None),
        (77.5, 9.262, 1.59282),
        (-373.518, d20, None),  # 20
        (-137.73, 2.1, 1.437),
        (112.417, 3.66, None),
        (310.249, 4.229, 1.6727),
        (-318.429, 3.0, None),
        (0.0, d25, None),  # 25
        (112.265, 7.836, 1.437),
        (-71.987, 3.685, None),
        (-65.51, 2.4, 1.7859),
        (65.515, 2.683, None),
        (65.454, 12.084, 1.437),  # 30
        (-66.412, 0.3, None),
        (36.753, 14.304, 1.437),
        (-152.48, 13.78, None),
        (-56.527, 2.2, 1.6968),
        (36.726, 4.945, None),  # 35
        (51.622, 8.632, 1.497),
        (-152.449, d37, None),
        (89.286, 6.098, 1.497),
        (0.0, 0.608, None),
        (90.889, 6.58, 1.59282),  # 40
        (0.0, 20.339, None),
        (0.0, 25.4, 1.5168),
        (0.0, 2.0, None),
        (0.0, 3.0, 1.48749),
        (0.0, 0.483, None),  # 45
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

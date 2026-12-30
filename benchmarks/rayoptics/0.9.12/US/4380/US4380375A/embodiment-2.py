"""Zoom lens, 10 elements, 36 to 68 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19
    1: (46.6, 39.65457),
    2: (0.4, 56.87484),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (98.38, 1.5, 1.65128),  # 1
        (31.0, 4.0, None),
        (68.274, 1.6, 1.6968),
        (35.7, 2.6, None),
        (63.36, 1.6, 1.79631),  # 5
        (54.8, 2.5, None),
        (35.21, 4.0, 1.79504),
        (73.869, d8, None),
        (39.2, 4.1, 1.62041),
        (-131.135, 2.6, None),  # 10
        (22.305, 6.05, 1.62041),
        (-170.0, 1.25, 1.62588),
        (82.75, 1.1, None),
        (-111.578, 5.35, 1.79886),
        (19.3, 3.05, None),  # 15
        (-44.728, 3.9, 1.62041),
        (-23.5, 0.1, None),
        (36.254, 1.95, 1.66755),
        (61.695, d19, None),  # 19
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
print(json.dumps(out))

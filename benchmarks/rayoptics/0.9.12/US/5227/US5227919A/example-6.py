"""Projection zoom lens, 11 elements, 136.87 to 263.27 mm, f/4.3 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d14, d20
    1: (4.25, 29.16, 26.86, 175.9842),
    2: (25.19, 15.81, 11.73, 183.5047),
    3: (36.46, 2.97, 2.99, 193.8362),
}


def rows(d3, d8, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (84.279, 3.0, 1.85501),  # 1
        (45.082, 11.04, 1.70557),
        (8148.5, d3, None),
        (366.559, 2.2, 1.71615),
        (58.609, 5.12, None),  # 5
        (-88.197, 2.2, 1.69979),
        (46.55, 4.86, 1.85501),
        (171.651, d8, None),
        (142.71, 4.82, 1.69979),
        (-121.323, 0.2, None),  # 10
        (99.903, 2.81, 1.69979),
        (206.085, 3.68, None),
        (-77.544, 2.5, 1.79191),
        (-176.898, d14, None),
        (1136.558, 2.5, 1.85501),  # 15
        (130.224, 2.81, None),
        (587.439, 6.49, 1.69979),
        (-115.698, 0.2, None),
        (-455.15, 4.66, 1.69979),
        (-124.607, d20, None),  # 20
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

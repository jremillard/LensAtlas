"""Macro lens, 8 elements, 51.5 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d16
    1: (1e10, 3.6, 0.727, 38.49969),
    2: (136.063, 7.52, 2.496, 60.72309),
    3: (81.2467, 7.32, 6.935, 77.42083),
}


def rows(d6, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (70.3184, 2.5451, 1.717),  # 1
        (-153.3443, 0.135, None),
        (19.1789, 3.15, 1.7859),
        (34.3091, 0.68, None),
        (83.1414, 1.299, 1.60342),  # 5
        (15.439, d6, None),
        (0.0, 3.3, None),
        (-16.4628, 2.5017, 1.7552),
        (-155.476, 5.0909, 1.7725),
        (-20.4045, 0.165, None),  # 10
        (48.3531, 3.1648, 1.713),
        (-99.7993, d12, None),
        (153.8758, 1.59, 1.60729),
        (30.8977, 1.83, None),
        (171.8386, 2.6597, 1.60342),  # 15
        (-135.5035, d16, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))

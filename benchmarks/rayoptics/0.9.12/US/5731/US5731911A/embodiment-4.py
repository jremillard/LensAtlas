"""Reproduction lens, 8 elements, 143 to 134.1 mm, f/10.8 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d16
    1: (2.3, 8.56, 40.0, 2.990288),
    2: (7.6, 8.38, 34.9, 3.029379),
}


def rows(d4, d7, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (19.07, 3.16, 1.6057),  # 1
        (-143.75, 1.99, 1.85),
        (21.45, 1.3, None),
        (0.0, d4, None),
        (22.14, 5.44, 1.5182),  # 5
        (-26.76, 2.5, 1.8467),
        (-51.25, d7, None),
        (30.54, 5.37, 1.5927),
        (-19.22, 3.6, 1.85),
        (37.23, 23.48, None),  # 10
        (-15.99, 2.59, 1.7725),
        (-65.13, 7.57, None),
        (174.4, 6.84, 1.6734),
        (-71.12, d14, None),
        (0.0, 3.0, 1.5168),  # 15
        (0.0, d16, None),  # 16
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

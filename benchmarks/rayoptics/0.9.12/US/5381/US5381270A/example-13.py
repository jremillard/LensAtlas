"""Zoom lens, 8 elements, 36 to 68 mm, f/3.95 to 7.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (9.23, 10.642549),
    2: (5.82, 22.758132),
    3: (3.5, 38.351494),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (15.924, 2.11, 1.60342),  # 1
        (40.387, 1.18, None),
        (-15.748, 1.76, 1.8061),
        (-4562.28, 1.5, None),
        (45.748, 0.81, 1.80518),  # 5
        (18.014, 0.6, None),
        (35.928, 2.46, 1.53172),
        (-19.137, 0.2, None),
        (24.738, 2.7, 1.48749),
        (-17.738, d10, None),  # 10
        (-507.013, 3.42, 1.5927),
        (-14.573, 0.75, None),
        (-16.3, 1.2, 1.7725),
        (-1203.94, 3.49, None),
        (-11.486, 1.3, 1.7725),  # 15
        (-37.736, d16, None),  # 16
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

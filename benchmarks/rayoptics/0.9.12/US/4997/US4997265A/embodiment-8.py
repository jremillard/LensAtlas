"""Reproduction lens, 6 elements, 169.94 mm, f/6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11, d13
    1: (3.1, 8.569, 9.819, 1.85, 490.7429),
    2: (0.5, 11.17, 11.17, 0.5, 357.3361),
    3: (1.85, 9.819, 8.569, 3.1, 230.2981),
}


def rows(d2, d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-58.952, 3.225, 1.72342),  # 1
        (-439.204, d2, None),
        (260.95, 11.534, 1.743),
        (-62.276, d4, None),
        (-42.449, 8.072, 1.71736),  # 5
        (-53.387, 0.5, None),
        (0.0, 0.5, None),
        (53.387, 8.072, 1.71736),
        (42.449, d9, None),
        (62.276, 11.534, 1.7433),  # 10
        (-260.95, d11, None),
        (439.204, 3.225, 1.72342),
        (58.952, d13, None),  # 13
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

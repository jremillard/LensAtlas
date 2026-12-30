"""Zoom lens, 12 elements, 72.5 to 48.3 mm, f/2.97 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15, d25
    1: (3.0, 28.414, 16.0, 9.350354),
    2: (19.075, 13.967, 23.0, 9.350085),
    3: (38.744, 2.5, 30.0, 9.349662),
}


def rows(d6, d11, d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (189.613, 2.5, 1.62041),  # 1
        (51.922, 8.5, None),
        (186.604, 2.5, 1.62041),
        (44.973, 2.0, None),
        (43.578, 6.5, 1.70055),  # 5
        (100.517, d6, None),
        (32.614, 2.1, 1.54072),
        (29.614, 4.0, None),
        (54.769, 8.0, 1.67),
        (-39.193, 2.0, 1.80518),  # 10
        (-87.819, d11, None),
        (46.438, 6.0, 1.7552),
        (65.485, 5.0, None),
        (-1037.119, 3.0, 1.65446),
        (46.889, d15, None),  # 15
        (-99.666, 2.5, 1.65446),
        (141.044, 4.0, None),
        (-1537.137, 8.0, 1.62041),
        (-54.444, 0.1, None),
        (124.089, 7.0, 1.62041),  # 20
        (-303.463, 0.1, None),
        (60.69, 7.0, 1.62041),
        (184.018, 5.0, None),
        (0.0, 40.0, 1.5168),
        (0.0, d25, None),  # 25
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

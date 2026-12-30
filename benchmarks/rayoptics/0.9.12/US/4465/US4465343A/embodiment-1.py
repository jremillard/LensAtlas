"""Zoom lens, 14 elements, 28.5 to 49 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d22, d25
    1: (18.58, 1.95, 38.285026),
    2: (10.28, 1.0, 44.795001),
    3: (1.0, 8.86, 53.357829),
}


def rows(d11, d22, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (88.532, 4.5, 1.60311),  # 1
        (359.143, 0.18, None),
        (42.817, 1.4, 1.7885),
        (18.067, 8.2, None),
        (5611.894, 1.2, 1.78831),  # 5
        (38.764, 3.8, None),
        (-852.399, 2.3, 1.7106),
        (-58.054, 0.8, 1.6405),
        (210.511, 0.2, None),
        (32.986, 3.5, 1.71736),  # 10
        (85.544, d11, None),
        (82.43, 2.8, 1.6),
        (-124.479, 0.1, None),
        (25.134, 3.36, 1.6),
        (74.138, 0.1, None),  # 15
        (29.361, 3.15, 1.72),
        (70.717, 4.0, None),
        (-69.099, 2.94, 1.80518),
        (-28.875, 0.8, 1.7569),
        (20.097, 3.92, None),  # 20
        (286.166, 3.85, 1.6228),
        (-26.711, d22, None),
        (53.036, 2.8, 1.48749),
        (-78.454, 0.8, 1.6398),
        (4230.541, d25, None),  # 25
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

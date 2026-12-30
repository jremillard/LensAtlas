"""Zoom projection lens, 13 elements, 29 to 40 mm, f/1.78 to 1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12, d17, d26
    1: (6.021, 6.814, 11.633, 4.783, 6.999394),
    2: (9.871, 3.023, 7.259, 9.098, 6.999714),
    3: (16.591, 0.3, 0.3, 12.06, 6.999799),
}


def rows(d4, d8, d12, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (158.364, 2.5, 1.62041),  # 1
        (41.832, 10.607, None),
        (-148.587, 2.5, 1.5168),
        (73.506, d4, None),
        (-698.134, 5.245, 1.744),  # 5
        (-78.884, 18.529, None),
        (59.455, 7.165, 1.62041),
        (-118.368, d8, None),
        (112.292, 2.5, 1.7552),
        (33.992, 5.22, 1.62041),  # 10
        (875.457, 2.153, None),
        (0.0, d12, None),
        (25.38, 4.561, 1.7552),
        (101.238, 2.5, 1.6172),
        (21.661, 7.303, None),  # 15
        (-53.191, 2.5, 1.7552),
        (45.406, d17, None),
        (-165.703, 2.5, 1.7552),
        (46.375, 8.0, 1.62041),
        (-48.735, 0.3, None),  # 20
        (106.483, 6.188, 1.62041),
        (-70.311, 0.3, None),
        (39.003, 6.177, 1.62041),
        (235.777, 2.0, None),
        (0.0, 27.0, 1.5168),  # 25
        (0.0, d26, None),  # 26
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

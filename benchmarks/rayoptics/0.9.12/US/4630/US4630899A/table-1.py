"""Zoom lens, 12 elements, 72 to 145.14 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d14, d22
    1: (5.012, 29.575, 1.0, 82.278172),
    2: (20.568, 14.019, 16.556, 82.244846),
    3: (31.598, 2.989, 27.586, 82.232223),
}


def rows(d3, d8, d14, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (127.524, 9.0, 1.66672),  # 1
        (-66.109, 2.5, 1.7552),
        (-245.758, d3, None),
        (-136.158, 1.35, 1.60311),
        (60.767, 2.44, None),  # 5
        (-64.282, 1.35, 1.60311),
        (50.461, 3.5, 1.7552),
        (-5835.54, d8, None),
        (226.548, 3.47, 1.60311),
        (-68.358, 0.15, None),  # 10
        (62.124, 1.4, 1.7552),
        (29.935, 4.4, 1.60311),
        (338.354, 4.4, None),
        (0.0, d14, None),
        (-48.874, 1.2, 1.53996),  # 15
        (23644.7, 0.15, None),
        (38.239, 3.31, 1.66755),
        (-1218.25, 5.74, None),
        (-134.584, 1.1, 1.6398),
        (35.217, 6.61, None),  # 20
        (239.927, 3.23, 1.6935),
        (-48.356, d22, None),  # 22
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

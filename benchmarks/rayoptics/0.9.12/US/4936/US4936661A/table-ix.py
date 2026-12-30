"""Zoom lens, 7 elements, 38.8 to 100.9 mm, f/3.8 to 8.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (13.551, 24.124, 10.71),
    2: (9.34, 22.44, 19.444),
    3: (0.5, 20.94, 51.878),
}


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-44.3183, 1.3, 1.77618),  # 1
        (28.1969, 1.0015, None),
        (27.202, 3.2, 1.81264),
        (80.9608, d4, None),
        (41.5626, 3.3, 1.51976),  # 5
        (-38.2214, 0.2, None),
        (17.4343, 4.1, 1.48912),
        (-31.0274, 3.4604, 1.81264),
        (296.1301, d9, None),
        (-10.6703, 1.2, 1.7762),  # 10
        (-25.183, 0.2, None),
        (-243.6491, 4.4, 1.81264),
        (-41.1776, d13, None),  # 13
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

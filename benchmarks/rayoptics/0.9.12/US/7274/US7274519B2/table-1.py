"""Zoom lens, 12 elements, 52.43 to 194 mm, f/4.4 to 6.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (1.5, 24.2, 40.950675),
    2: (32.1, 7.7, 52.76623),
    3: (37.4, 0.1, 62.948482),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (111.02, 1.0, 1.834),  # 1
        (49.68, 4.3, 1.497),
        (5398.88, 0.1, None),
        (65.08, 4.1, 1.4875),
        (-207.98, d5, None),  # 5
        (-273.31, 2.9, 1.7552),
        (-25.11, 1.0, 1.6204),
        (40.08, 2.7, None),
        (-26.53, 1.0, 1.651),
        (-1937.26, d10, None),  # 10
        (0.0, 1.5, None),
        (54.7, 4.7, 1.5163),
        (-20.93, 1.0, 1.7552),
        (-54.03, 0.1, None),
        (23.26, 3.9, 1.4875),  # 15
        (1935.87, 20.8, None),
        (52.21, 1.0, 1.651),
        (13.64, 3.7, 1.5814),
        (-92.49, 1.6, None),
        (-16.2, 1.5, 1.744),  # 20
        (-41.82, d21, None),  # 21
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

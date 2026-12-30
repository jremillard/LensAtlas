"""Zoom lens, 12 elements, 24.5 to 49.1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19, d22
    1: (24.13, 1.0, 36.838466),
    2: (10.24, 6.02, 43.346329),
    3: (1.0, 14.3, 51.920988),
}


def rows(d8, d19, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (88.532, 4.5, 1.60311),  # 1
        (292.799, 0.18, None),
        (39.109, 1.4, 1.7885),
        (18.799, 8.2, None),
        (268.43, 1.2, 1.7885),  # 5
        (28.012, 7.38, None),
        (30.42, 3.5, 1.75),
        (57.9, d8, None),
        (62.519, 2.3, 1.60311),
        (-258.303, 0.1, None),  # 10
        (28.882, 2.8, 1.60311),
        (64.292, 0.1, None),
        (24.409, 2.6, 1.7425),
        (60.125, 4.0, None),
        (-75.34, 2.3, 1.80518),  # 15
        (-24.909, 0.8, 1.7569),
        (19.844, 2.4, None),
        (331.597, 3.3, 1.6),
        (-25.033, d19, None),
        (55.999, 2.8, 1.48749),  # 20
        (-51.071, 1.0, 1.6398),
        (-306.497, d22, None),  # 22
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

"""Zoom lens, 10 elements, 36.22 to 101.85 mm, f/2.9 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (19.34, 8.49, 11.35585),
    2: (9.26, 2.98, 33.10275),
    3: (0.89, 0.86, 59.58138),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-72.15, 1.7, 1.6968),  # 1
        (24.07, 2.44, None),
        (28.01, 4.1, 1.68893),
        (166.66, d4, None),
        (46.03, 3.25, 1.48749),  # 5
        (-53.87, 0.2, None),
        (22.75, 5.97, 1.58267),
        (-22.75, 1.98, 1.84666),
        (93.76, 1.48, None),
        (0.0, 3.1, None),  # 10
        (45.81, 1.23, 1.834),
        (22.25, 1.13, None),
        (60.32, 3.5, 1.68893),
        (-31.53, d14, None),
        (283.83, 3.69, 1.62004),  # 15
        (-24.21, 2.33, None),
        (-20.32, 1.2, 1.744),
        (68.93, 4.47, None),
        (-18.45, 1.5, 1.62299),
        (-31.43, d20, None),  # 20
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

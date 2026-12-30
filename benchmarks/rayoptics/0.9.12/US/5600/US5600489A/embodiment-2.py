"""Zoom lens for a copying machine, 6 elements, 209.5 to 185.5 mm, f/7 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d11, d13
    1: (1.517, 1.457, 391.2602),
    2: (13.232, 11.947, 244.1821),
    3: (14.0, 11.0, 524.2146),
}


def rows(d2, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-155.19, 3.6, 1.5182),  # 1
        (2083.9, d2, None),
        (52.85, 5.5, 1.713),
        (100.24, 0.3, None),
        (53.45, 5.0, 1.713),  # 5
        (96.42, 3.7, None),
        (1163.05, 3.0, 1.5927),
        (37.46, 4.6, None),
        (0.0, 5.0, None),
        (77.57, 5.8, 1.7495),  # 10
        (-240.25, d11, None),
        (120.34, 3.5, 1.5407),
        (69.3, d13, None),  # 13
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

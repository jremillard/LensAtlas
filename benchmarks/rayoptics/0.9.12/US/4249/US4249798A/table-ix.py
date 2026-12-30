"""Zoom lens, 7 elements, 1 to 3 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.051  # no value depends on it

POSITIONS = {  # d4, d8, d10, d14
    1: (3.24, 0.12, 0.85, 0.6784832),
    2: (2.1, 0.12, 1.99, 0.6334338),
    3: (1.14, 0.15, 2.92, 0.7102466),
}


def rows(d4, d8, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (54.17, 0.13, 1.805),  # 1
        (-5.77, 0.005, None),
        (-26.81, 0.09, 1.656),
        (1.19, d4, None),
        (1.35, 0.22, 1.713),  # 5
        (-4.17, 0.005, None),
        (0.77, 0.19, 1.697),
        (2.36, d8, None),
        (46.38, 0.16, 1.805),
        (0.5, d10, None),  # 10
        (1.05, 0.05, 1.806),
        (0.87, 0.005, None),
        (0.88, 0.17, 1.493),
        (-5.02, d14, None),  # 14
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

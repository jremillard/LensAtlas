"""Zoom lens, 6 elements, 1 to 3 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.051  # no value depends on it

POSITIONS = {  # d4, d8, d10, d12
    1: (3.3, 0.13, 1.0, 0.6531046),
    2: (2.2, 0.12, 2.11, 0.6535477),
    3: (1.25, 0.14, 3.04, 0.7808875),
}


def rows(d4, d8, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (7.53, 0.13, 1.806),  # 1
        (-4.26, 0.005, None),
        (-4.57, 0.09, 1.697),
        (1.22, d4, None),
        (1.26, 0.24, 1.71),  # 5
        (-4.37, 0.005, None),
        (0.74, 0.2, 1.708),
        (2.28, d8, None),
        (-68.34, 0.05, 1.805),
        (0.51, d10, None),  # 10
        (1.49, 0.16, 1.603),
        (-8.3, d12, None),  # 12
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

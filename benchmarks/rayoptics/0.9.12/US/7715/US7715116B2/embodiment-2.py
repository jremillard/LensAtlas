"""Telephoto lens, 8 elements, 291 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d12, d14
    1: (8.0, 54.92, 85.933271),
    2: (8.99, 53.94, 85.93344),
    3: (21.4, 41.52, 85.948013),
}


def rows(d9, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (168.18, 7.73, 1.48749),  # 1
        (26148.242, 0.5, None),
        (75.811, 12.5, 1.43875),
        (-943.831, 2.59, None),
        (-780.669, 5.0, 1.8044),  # 5
        (359.299, 35.11, None),
        (60.388, 2.5, 1.744),
        (32.935, 9.96, 1.497),
        (554.073, d9, None),
        (-507.788, 4.62, 1.80518),  # 10
        (-90.138, 2.0, 1.57135),
        (41.762, d12, None),
        (-53.532, 4.0, 1.80518),
        (-49.805, d14, None),  # 14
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
print(json.dumps(out))

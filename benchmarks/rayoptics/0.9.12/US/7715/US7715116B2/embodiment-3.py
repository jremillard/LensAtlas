"""Telephoto lens, 8 elements, 290.98 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d12, d14
    1: (14.17, 71.16, 53.971437),
    2: (15.22, 70.11, 53.971295),
    3: (28.3, 57.03, 54.000012),
}


def rows(d9, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (159.014, 8.09, 1.48749),  # 1
        (-1026.964, 0.5, None),
        (79.162, 10.55, 1.43875),
        (948.739, 9.15, None),
        (0.0, 3.5, 1.804),  # 5
        (186.305, 42.15, None),
        (55.547, 2.87, 1.74399),
        (32.594, 9.23, 1.497),
        (1795.98, d9, None),
        (-299.442, 4.13, 1.84666),  # 10
        (-69.493, 2.2, 1.5714),
        (35.265, d12, None),
        (-80.988, 3.5, 1.65),
        (-54.934, d14, None),  # 14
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

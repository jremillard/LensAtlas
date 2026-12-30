"""Laser scanning lens, 6 elements, 100 to 70 mm, f/50. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 780.0  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d7, d13
    1: (2.67, 2.33, 123.564462),
    2: (12.33, 16.14, 100.099428),
}


def rows(d1, d7, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (-16.762, 2.17, 1.6),
        (-28.701, 1.33, None),
        (-41.74, 2.33, 1.6),
        (-23.835, 2.0, None),  # 5
        (-37.347, 2.67, 1.6),
        (-188.53, d7, None),
        (-194.24, 6.67, 1.65),
        (-50.758, 0.33, None),
        (3488.9, 10.0, 1.64),  # 10
        (-108.55, 0.29, None),
        (332.53, 10.0, 1.73),
        (-326.66, d13, None),  # 13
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
print(json.dumps(out))

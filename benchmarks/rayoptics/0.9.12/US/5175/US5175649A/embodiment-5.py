"""Zoom lens, 6 elements, 10 to 20 mm, f/4 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (16.359, 4.586, 1.159961),
    2: (7.582, 7.532, 1.157812),
    3: (1.0, 11.951, 1.152302),
}


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (219.5134, 1.0, 1.7725),  # 1
        (9.64, 3.0363, None),
        (11.947, 1.9, 1.80518),
        (17.7744, d4, None),
        (22.3008, 1.9, 1.757),  # 5
        (-21.5575, 0.2, None),
        (7.6777, 3.4103, 1.53172),
        (-14.6228, 3.7264, 1.78472),
        (5.7788, 5.9343, None),
        (18.1354, 1.9, 1.7725),  # 10
        (-41.9515, d11, None),
        (0.0, 0.6, 1.51633),
        (0.0, d13, None),  # 13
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

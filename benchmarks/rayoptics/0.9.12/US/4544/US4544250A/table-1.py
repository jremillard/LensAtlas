"""Zoom lens, 12 elements, 13.34 to 63.38 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.67  # no value depends on it

POSITIONS = {  # d5, d10, d13
    1: (1.53, 20.04, 7.28),
    2: (16.34, 11.62, 0.88),
    3: (20.1, 1.48, 7.27),
}


def rows(d5, d10, d13):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (87.78, 2.0, 1.80518),  # 1
        (36.48, 7.9, 1.58913),
        (-98.96, 0.15, None),
        (28.34, 4.8, 1.58913),
        (92.83, d5, None),  # 5
        (-743.0, 0.9, 1.697),
        (12.49, 2.88, None),
        (-16.9, 0.9, 1.6935),
        (12.94, 4.0, 1.80518),
        (-860.62, d10, None),  # 10
        (39.17, 5.2, 1.62374),
        (-17.26, 0.9, 1.80518),
        (-42.56, d13, None),
        (0.0, 7.5, 1.51633),
        (0.0, 2.0, None),  # 15
        (0.0, 2.5, None),
        (31.3, 2.7, 1.713),
        (-65.65, 1.8, None),
        (-27.22, 1.6, 1.80518),
        (-46.68, 16.0, None),  # 20
        (21.08, 0.9, 1.84666),
        (12.95, 1.5, None),
        (16.98, 2.8, 1.6968),
        (-80.24, 5.0, None),
        (0.0, 5.0, 1.51633),  # 25
        (0.0, 5.0, None),  # 26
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

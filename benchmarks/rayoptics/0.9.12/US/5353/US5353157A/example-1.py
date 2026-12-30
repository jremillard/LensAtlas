"""Zoom lens, 11 elements, 1 to 7.67 mm, f/2.05 to 2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d23
    1: (0.2, 2.93, 1.34, 1.208614),
    2: (1.24, 1.89, 1.04, 1.512269),
    3: (2.5, 0.63, 1.64, 0.9215662),
}


def rows(d5, d10, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (7.8663, 0.1667, 1.80518),  # 1
        (3.3829, 0.7222, 1.51633),
        (-8.0915, 0.0278, None),
        (2.5531, 0.4028, 1.60311),
        (6.2798, d5, None),  # 5
        (16.673, 0.1111, 1.6968),
        (1.0768, 0.4891, None),
        (-1.5016, 0.0972, 1.6968),
        (1.5016, 0.375, 1.84666),
        (-14.9686, d10, None),  # 10
        (0.0, 0.2778, None),
        (2.7842, 0.3333, 1.63854),
        (-4.5959, 0.0832, None),
        (-2.156, 0.1111, 1.80518),
        (-3.2269, d15, None),  # 15
        (4.3594, 0.1111, 1.84666),
        (1.9151, 0.0193, None),
        (2.1825, 0.3472, 1.51633),
        (-3.9148, 0.0208, None),
        (2.7545, 0.2778, 1.51633),  # 20
        (-219.0174, 0.6944, None),
        (0.0, 0.8333, 1.51633),
        (0.0, d23, None),  # 23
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

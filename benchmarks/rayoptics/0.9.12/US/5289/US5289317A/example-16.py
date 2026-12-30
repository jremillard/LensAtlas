"""Zoom lens, 10 elements, 36.2 to 130.52 mm, f/3.6 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (24.24, 12.41, 11.01542),
    2: (8.95, 3.64, 42.61416),
    3: (0.99, 0.48, 80.05319),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-93.07, 1.75, 1.7725),  # 1
        (24.99, 1.97, None),
        (27.34, 4.98, 1.68893),
        (235.34, d4, None),
        (36.39, 2.94, 1.51633),  # 5
        (-114.42, 0.2, None),
        (29.41, 5.48, 1.58267),
        (-25.99, 1.6, 1.84666),
        (279.52, 5.82, None),
        (0.0, 1.15, None),  # 10
        (59.15, 1.33, 1.834),
        (24.49, 0.76, None),
        (51.41, 2.45, 1.68893),
        (-45.44, d14, None),
        (57.07, 3.43, 1.59551),  # 15
        (-36.03, 0.12, None),
        (376.81, 1.3, 1.834),
        (35.32, 5.3, None),
        (-14.65, 1.5, 1.60311),
        (-84.79, d20, None),  # 20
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

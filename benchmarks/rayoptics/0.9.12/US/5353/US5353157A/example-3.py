"""Zoom lens, 11 elements, 1 to 7.71 mm, f/2.05 to 2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d22
    1: (0.21, 2.93, 1.46, 1.097117),
    2: (1.25, 1.89, 1.16, 1.402337),
    3: (2.51, 0.63, 1.77, 0.793177),
}


def rows(d5, d10, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (8.0315, 0.1667, 1.80518),  # 1
        (3.3249, 0.75, 1.51633),
        (-7.7696, 0.0278, None),
        (2.501, 0.4028, 1.60311),
        (5.9842, d5, None),  # 5
        (18.3188, 0.1111, 1.6968),
        (1.0726, 0.4902, None),
        (-1.4958, 0.0972, 1.6968),
        (1.4958, 0.3889, 1.84666),
        (-13.6255, d10, None),  # 10
        (0.0, 0.2778, None),
        (3.1523, 0.3333, 1.65844),
        (-4.3235, 0.0862, None),
        (-2.0668, 0.1111, 1.80518),
        (-2.8224, d15, None),  # 15
        (3.8221, 0.1111, 1.84666),
        (1.5873, 0.3889, 1.51633),
        (-4.1634, 0.0208, None),
        (2.8249, 0.2778, 1.51633),
        (33.6607, 0.6944, None),  # 20
        (0.0, 0.8333, 1.51633),
        (0.0, d22, None),  # 22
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

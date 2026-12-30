"""Zoom lens, 22 elements, 9 to 126 mm, f/1.9 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.45  # no value depends on it

POSITIONS = {  # d10, d17, d20, d41
    1: (0.9, 47.5, 3.3, 8.268304),
    2: (29.87, 13.91, 7.92, 8.269366),
    3: (47.33, 3.56, 0.81, 8.28967),
}


def rows(d10, d17, d20, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (-268.28, 2.5, 1.76859),  # 1
        (155.18, 3.25, None),
        (218.67, 9.08, 1.43496),
        (-245.12, 13.18, None),
        (273.95, 9.66, 1.49845),  # 5
        (-152.54, 0.15, None),
        (110.93, 8.65, 1.49845),
        (-470.97, 0.15, None),
        (50.11, 6.22, 1.69979),
        (83.23, d10, None),  # 10
        (52.49, 1.0, 1.88814),
        (16.08, 4.89, None),
        (-184.06, 0.8, 1.80811),
        (312.48, 3.84, None),
        (-19.58, 0.8, 1.77621),  # 15
        (24.9, 4.63, 1.85501),
        (-52.52, d17, None),
        (-25.33, 0.9, 1.77621),
        (78.18, 2.71, 1.81265),
        (-135.54, d20, None),  # 20
        (0.0, 2.99, None),
        (192.33, 5.85, 1.72794),
        (-29.38, 0.1, None),
        (62.9, 7.03, 1.48915),
        (-25.31, 1.4, 1.88814),  # 25
        (-133.09, 0.1, None),
        (54.58, 7.19, 1.51678),
        (-27.97, 1.5, 1.82017),
        (109.75, 20.13, None),
        (432.94, 6.58, 1.5343),  # 30
        (-35.06, 0.15, None),
        (-225.5, 1.5, 1.83932),
        (32.91, 5.88, 1.48915),
        (-180.72, 0.15, None),
        (93.34, 6.22, 1.48915),  # 35
        (-34.43, 1.4, 1.83932),
        (-66.84, 0.15, None),
        (60.13, 4.88, 1.48915),
        (-100.76, 3.4, None),
        (0.0, 55.5, 1.51825),  # 40
        (0.0, d41, None),  # 41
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

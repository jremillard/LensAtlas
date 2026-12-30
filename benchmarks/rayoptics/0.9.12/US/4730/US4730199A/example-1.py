"""Zoom lens for a small reflex camera, 36.3 to 102 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d23, d24, d30
    1: (1.79, 18.86, 0.32, 1.2, 17.313),
    2: (7.66, 12.99, 2.22, 4.0, 17.2902),
    3: (13.23, 7.42, 4.43, 7.2, 17.2196),
    4: (19.18, 1.47, 6.77, 10.7, 17.0833),
}


def rows(d5, d13, d23, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (231.69, 2.25, 1.80518),  # 1
        (60.86, 7.86, 1.60311),
        (-113.75, 0.12, None),
        (33.0, 4.0, 1.60311),
        (65.0, d5, None),  # 5
        (180.32, 1.2, 1.804),
        (16.04, 4.92, None),
        (-44.41, 1.15, 1.83481),
        (66.9, 0.23, None),
        (30.47, 4.5, 1.80518),  # 10
        (-34.74, 0.67, None),
        (-22.94, 1.15, 1.804),
        (-82.09, d13, None),
        (0.0, 1.0, None),
        (85.0, 2.42, 1.6516),  # 15
        (-103.53, 0.1, None),
        (35.62, 2.98, 1.72),
        (189.21, 0.1, None),
        (18.15, 7.59, 1.54072),
        (-140.51, 2.46, 1.84665),  # 20
        (14.94, 3.22, None),
        (52.19, 2.9, 1.59551),
        (-39.09, d23, None),
        (0.0, d24, None),
        (0.0, 18.0, 1.51633),  # 25
        (0.0, 2.5, None),
        (0.0, 4.7, None),
        (-34.86, 1.3, 1.883),
        (83.9, 8.5, 1.56732),
        (-25.81, d30, None),  # 30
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["fa"] = None  # this program cannot calculate it
out["fb"] = None  # this program cannot calculate it
out["fc"] = None  # this program cannot calculate it
out["fd"] = None  # this program cannot calculate it
print(json.dumps(out))

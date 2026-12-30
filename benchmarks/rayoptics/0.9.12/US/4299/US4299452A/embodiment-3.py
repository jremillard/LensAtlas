"""Zoom lens, 8 elements, 100 to 191.7 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (80.75, 142.6707),
    2: (28.56, 183.2698),
    3: (5.86, 217.1201),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (164.8231, 5.56, 1.65844),  # 1
        (57.3466, 16.0, None),
        (-315.5245, 3.61, 1.65844),
        (119.4922, 12.34, None),
        (102.9216, 9.72, 1.60342),  # 5
        (-923.974, d6, None),
        (124.2773, 7.78, 1.65844),
        (-861.739, 0.42, None),
        (82.2475, 9.44, 1.60311),
        (197.0104, 7.22, None),  # 10
        (73.5102, 8.55, 1.60311),
        (132.9075, 3.79, None),
        (-437.221, 10.34, 1.80518),
        (57.8737, 8.57, None),
        (618.1303, 7.5, 1.63636),  # 15
        (-85.2843, d16, None),  # 16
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
out["f_front"] = None  # this program cannot calculate it
print(json.dumps(out))

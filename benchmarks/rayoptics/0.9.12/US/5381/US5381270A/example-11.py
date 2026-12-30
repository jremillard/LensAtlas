"""Zoom lens, 8 elements, 36 to 68 mm, f/3.95 to 7.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (8.84, 9.893718),
    2: (5.66, 21.289526),
    3: (3.5, 35.88574),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (23.549, 2.25, 1.62004),  # 1
        (299.111, 1.07, None),
        (-18.463, 0.8, 1.834),
        (-498.28, 4.45, None),
        (-122.271, 3.13, 1.48749),  # 5
        (-7.92, 0.8, 1.834),
        (-11.173, 0.2, None),
        (21.835, 2.84, 1.48749),
        (-83.739, d9, None),
        (-552.789, 3.37, 1.5927),  # 10
        (-14.264, 0.96, None),
        (-14.575, 1.2, 1.7725),
        (3683.9, 3.48, None),
        (-11.523, 1.3, 1.7725),
        (-35.023, d15, None),  # 15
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

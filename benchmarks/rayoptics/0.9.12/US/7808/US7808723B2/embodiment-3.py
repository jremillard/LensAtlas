"""Camera lens, 9 elements, 56.36 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d15
    1: (1e10, 1.0),
    2: (343.84, 13.18),
}


def rows(d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (54.3, 4.85, 1.7725),  # 1
        (373.73, 0.1, None),
        (29.989, 5.98, 1.8061),
        (53.34, 2.55, None),
        (66.762, 1.41, 1.69895),  # 5
        (19.465, 9.58, None),
        (-150.0, 2.0, 1.58144),
        (0.0, 5.51, None),
        (-19.38, 1.5, 1.76182),
        (75.21, 9.42, 1.834),  # 10
        (-29.25, 0.1, None),
        (-244.668, 3.38, 1.8061),
        (-60.0, 0.1, None),
        (110.0, 3.78, 1.5924),
        (-177.69, d15, None),  # 15
        (0.0, 3.0, 1.48749),
        (-181.168, 37.62, None),
        (0.0, 2.0, 1.51633),
        (0.0, 0.02, None),  # 19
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))

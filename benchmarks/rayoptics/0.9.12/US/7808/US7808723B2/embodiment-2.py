"""Camera lens, 9 elements, 56.07 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d15
    1: (1e10, 1.0),
    2: (346.36, 13.3),
}


def rows(d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (65.569, 4.32, 1.7725),  # 1
        (550.208, 0.1, None),
        (29.28, 5.74, 1.8061),
        (56.32, 3.22, None),
        (66.392, 1.41, 1.69895),  # 5
        (19.998, 8.35, None),
        (-150.0, 2.0, 1.58144),
        (0.0, 5.44, None),
        (-20.096, 1.35, 1.76182),
        (65.043, 8.85, 1.834),  # 10
        (-29.563, 0.1, None),
        (-332.532, 3.55, 1.7859),
        (-65.707, 0.1, None),
        (115.451, 3.46, 1.7725),
        (-385.834, d15, None),  # 15
        (0.0, 3.0, 1.48749),
        (-170.312, 37.39, None),
        (0.0, 2.0, 1.51633),
        (0.0, 0.0, None),  # 19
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

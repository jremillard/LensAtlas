"""Macro lens with image stabilizer, 9 elements, 80 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d15, d19
    1: (1e10, 4.0, 12.638, 34.8091),
    2: (210.446, 9.949, 2.131, 63.9789),
    3: (136.557, 26.713, 1.25, 66.9757),
}


def rows(d8, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (102.412, 2.56, 1.5168),  # 1
        (-147.889, 0.12, None),
        (39.486, 4.0, 1.51763),
        (550.264, 0.12, None),
        (17.405, 4.4, 1.6968),  # 5
        (63.806, 0.5, None),
        (69.054, 2.0, 1.74),
        (13.417, d8, None),
        (-95.604, 2.0, 1.6968),
        (30.082, 1.5, None),  # 10
        (21.065, 2.0, 1.84666),
        (22.976, 3.2, None),
        (0.0, 3.76, None),
        (-49.039, 2.704, 1.6968),
        (-32.024, d15, None),  # 15
        (-20.453, 2.24, 1.80741),
        (-26.087, 0.12, None),
        (138.473, 3.2, 1.58913),
        (-45.159, d19, None),  # 19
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))

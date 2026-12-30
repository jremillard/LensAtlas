"""Zoom lens, 14 elements, 12.5 to 75 mm, f/1.65 to 1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 15
EPD = 0.62  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (1.221, 28.675, 4.288, -0.001219054),
    2: (30.571, 3.127, 0.485, -0.0007612559),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (101.143, 1.739, 1.79191),  # 1
        (47.046, 8.79, 1.59143),
        (-127.845, 0.098, None),
        (36.375, 4.883, 1.59143),
        (74.271, d5, None),  # 5
        (100.166, 0.801, 1.72341),
        (17.576, 4.835, None),
        (-21.703, 0.801, 1.72341),
        (19.417, 3.78, 1.81262),
        (-237.68, d10, None),  # 10
        (-33.107, 0.801, 1.72794),
        (-334.076, d12, None),
        (112.912, 5.411, 1.70558),
        (-30.76, 1.807, None),
        (0.0, 1.66, None),  # 15
        (50.604, 4.542, 1.62508),
        (-75.801, 2.149, None),
        (-27.512, 1.465, 1.81262),
        (-152.164, 0.098, None),
        (24.115, 5.762, 1.64128),  # 20
        (-320.217, 12.736, None),
        (-62.407, 1.27, 1.81262),
        (17.953, 1.465, None),
        (46.397, 3.907, 1.64128),
        (-25.769, 0.098, None),  # 25
        (16.223, 3.125, 1.62409),
        (72.764, 12.32, None),
        (0.0, 5.0, 1.51824),
        (0.0, d29, None),  # 29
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
print(json.dumps(out))

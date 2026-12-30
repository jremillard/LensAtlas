"""Zoom lens, 10 elements, 36.2 to 101.51 mm, f/2.9 to 6.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (18.32, 11.65, 11.275523),
    2: (8.68, 3.51, 35.308688),
    3: (0.97, 0.47, 62.275301),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-65.2, 1.7, 1.7725),  # 1
        (28.29, 2.56, None),
        (33.11, 4.27, 1.72825),
        (946.73, d4, None),
        (50.03, 2.8, 1.51633),  # 5
        (-80.62, 0.2, None),
        (29.19, 4.84, 1.57135),
        (-25.51, 2.1, 1.84666),
        (394.09, 1.28, None),
        (0.0, 5.7, None),  # 10
        (59.07, 1.18, 1.834),
        (26.22, 1.56, None),
        (52.16, 3.02, 1.69895),
        (-41.07, d14, None),
        (112.67, 3.83, 1.58144),  # 15
        (-36.04, 4.74, None),
        (-24.03, 1.2, 1.834),
        (370.96, 1.51, None),
        (-61.76, 1.5, 1.62299),
        (114.89, d20, None),  # 20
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

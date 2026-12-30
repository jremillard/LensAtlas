"""Zoom lens, 12 elements, 103 to 290.02 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d14, d17, d22
    1: (7.58, 25.7, 3.62, 26.58, 42.233276),
    2: (30.12, 14.31, 15.01, 18.43, 50.403691),
    3: (53.58, 3.43, 25.89, 1.58, 67.267318),
}


def rows(d5, d9, d14, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (151.419, 2.7, 1.80518),  # 1
        (85.522, 7.2, 1.48749),
        (-219.368, 0.2, None),
        (61.836, 4.8, 1.48749),
        (167.012, d5, None),  # 5
        (-85.347, 1.4, 1.83481),
        (29.329, 2.42, None),
        (35.612, 3.6, 1.78472),
        (2177.654, d9, None),
        (0.0, 8.5, None),  # 10
        (-252.784, 1.6, 1.84666),
        (87.928, 2.6, None),
        (96.615, 5.3, 1.61772),
        (-37.882, d14, None),
        (39.984, 6.5, 1.48749),  # 15
        (-38.235, 1.4, 1.834),
        (-92.14, d17, None),
        (-514.962, 1.2, 1.83481),
        (53.917, 1.3, None),
        (-148.709, 1.1, 1.83481),  # 20
        (22.894, 3.2, 1.76182),
        (384.995, d22, None),  # 22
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

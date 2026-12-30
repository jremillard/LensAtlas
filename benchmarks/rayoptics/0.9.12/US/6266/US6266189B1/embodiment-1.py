"""Zoom lens, 13 elements, 83 to 234 mm, f/4.6 to 5.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d13, d20, d25
    1: (3.3, 2.0, 20.453, 19.811, 29.185719),
    2: (26.272, 4.0, 4.949, 9.14, 54.140933),
    3: (39.846, 6.0, 1.0, 0.9, 67.82877),
}


def rows(d5, d11, d13, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (97.345, 1.7, 1.61293),  # 1
        (48.265, 6.46, 1.4931),
        (-1091.036, 0.1, None),
        (57.984, 3.82, 1.4931),
        (810.051, d5, None),  # 5
        (-73.346, 1.83, 1.713),
        (34.239, 3.0, None),
        (39.6, 2.75, 1.67339),
        (-3349.859, 2.0, None),
        (-35.714, 1.215, 1.51728),  # 10
        (-29.097, d11, None),
        (-24.999, 1.215, 1.51728),
        (-30.588, d13, None),
        (0.0, 1.38, None),
        (60.43, 1.3, 1.84666),  # 15
        (26.308, 2.46, None),
        (41.552, 2.84, 1.5168),
        (-115.365, 0.4, None),
        (36.133, 4.55, 1.5168),
        (-42.506, d20, None),  # 20
        (214.395, 1.08, 1.713),
        (23.976, 1.54, None),
        (-181.698, 3.48, 1.67339),
        (-18.797, 1.13, 1.7545),
        (0.0, d25, None),  # 25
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

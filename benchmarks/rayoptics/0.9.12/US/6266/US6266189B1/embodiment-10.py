"""Zoom lens, 13 elements, 82.2 to 233.6 mm, f/4.6 to 6.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25
    1: (3.3, 20.004, 20.26, 29.191347),
    2: (27.89, 4.713, 9.024, 54.049297),
    3: (41.425, 1.036, 0.874, 70.21982),
}


def rows(d5, d13, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (100.722, 1.7, 1.61293),  # 1
        (49.221, 6.46, 1.4931),
        (-1678.106, 0.1, None),
        (56.111, 3.82, 1.4931),
        (859.262, d5, None),  # 5
        (-69.399, 1.83, 1.713),
        (34.412, 3.0, None),
        (38.193, 2.75, 1.67339),
        (1893.115, 2.0, None),
        (-35.714, 1.215, 1.51728),  # 10
        (-29.097, 2.0, None),
        (-24.999, 1.215, 1.51728),
        (-30.588, d13, None),
        (0.0, 1.38, None),
        (60.855, 1.3, 1.84666),  # 15
        (26.095, 2.46, None),
        (41.45, 2.84, 1.5168),
        (-111.975, 0.4, None),
        (35.623, 4.55, 1.5168),
        (-42.96, d20, None),  # 20
        (206.481, 1.08, 1.713),
        (24.106, 1.54, None),
        (-195.003, 3.48, 1.67339),
        (-18.789, 1.13, 1.7545),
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

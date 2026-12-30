"""Zoom lens, 11 elements, 9.27 to 52.38 mm, f/1.56 to 2.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d10, d17, d26
    1: (1.0, 19.842, 11.023, 6.989, 1.739988),
    2: (12.575, 8.267, 6.599, 11.414, 1.73954),
    3: (19.842, 1.0, 0.019, 17.994, 1.738599),
}


def rows(d4, d9, d10, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (27.5339, 1.5, 1.84666),  # 1
        (19.2203, 0.16, None),
        (19.6352, 5.7, 1.713),
        (170.0287, d4, None),
        (60.1293, 0.9, 1.834),  # 5
        (10.9451, 3.2, None),
        (-18.5112, 0.8, 1.63854),
        (16.2958, 3.2, 1.84666),
        (-100.1631, d9, None),
        (0.0, d10, None),  # 10
        (38.4186, 3.1, 1.6968),
        (-51.2382, 0.2, None),
        (17.0011, 3.3, 1.60311),
        (258.8131, 1.0, None),
        (-29.8674, 1.0, 1.84666),  # 15
        (35.4843, 3.4, 1.6968),
        (-30.5387, d17, None),
        (242.5055, 3.0, 1.7495),
        (-13.974, 1.0, None),
        (-9.709, 1.0, 1.801),  # 20
        (-25.6445, 1.5, None),
        (0.0, 1.6, 1.51633),
        (0.0, 4.4, 1.54771),
        (0.0, 1.5, None),
        (0.0, 0.6, 1.51633),  # 25
        (0.0, d26, None),  # 26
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

"""Zoom lens, 11 elements, 9.27 to 52.38 mm, f/1.56 to 2.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d10, d17, d26
    1: (1.0, 19.946, 11.038, 6.989, 1.37059),
    2: (12.502, 8.444, 6.749, 11.279, 1.369897),
    3: (19.946, 1.0, 0.732, 17.295, 1.370221),
}


def rows(d4, d9, d10, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (26.3524, 1.5, 1.84666),  # 1
        (19.2969, 0.16, None),
        (19.8317, 5.7, 1.6968),
        (159.5293, d4, None),
        (96.748, 0.9, 1.834),  # 5
        (11.228, 3.2, None),
        (-17.3804, 0.8, 1.63854),
        (16.8698, 3.2, 1.84666),
        (-73.6884, d9, None),
        (0.0, d10, None),  # 10
        (41.7164, 3.1, 1.6968),
        (-39.8526, 0.2, None),
        (18.2916, 3.3, 1.60311),
        (664.719, 1.0, None),
        (-29.5242, 1.0, 1.84666),  # 15
        (36.9394, 3.4, 1.6968),
        (-30.8119, d17, None),
        (23.5455, 1.0, 1.801),
        (9.162, 1.0, None),
        (14.0184, 3.0, 1.7495),  # 20
        (-106.8065, 1.8, None),
        (0.0, 1.6, 1.51633),
        (0.0, 4.4, 1.54771),
        (0.0, 2.6, None),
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

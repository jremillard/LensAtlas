"""Zoom lens, 10 elements, 9.27 to 26.19 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d11, d25
    1: (0.6, 0.8, 14.209, 0.575383),
    2: (7.625, 1.481, 6.503, 0.575511),
    3: (13.509, 0.8, 1.3, 0.575261),
}


def rows(d4, d9, d11, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (21.9333, 1.5, 1.84666),  # 1
        (16.573, 0.7, None),
        (18.0721, 6.5, 1.6968),
        (-2286.1934, d4, None),
        (70.3935, 0.9, 1.834),  # 5
        (9.2358, 2.9, None),
        (-16.7332, 0.9, 1.6968),
        (15.0, 1.6, 1.69895),
        (39.5957, d9, None),
        (27.6482, 2.1, 1.84666),  # 10
        (-62.4928, d11, None),
        (0.0, 1.5, None),
        (14.5675, 6.4043, 1.8061),
        (-50.1841, 0.75, None),
        (-15.0522, 2.6651, 1.84666),  # 15
        (17.2822, 1.3423, None),
        (56.1518, 3.6, 1.6968),
        (-14.5156, 0.15, None),
        (24.798, 2.9, 1.6968),
        (-46.2758, 4.1, None),  # 20
        (0.0, 10.1, 1.51633),
        (0.0, 5.1, 1.54771),
        (0.0, 1.21, None),
        (0.0, 0.6, 1.48749),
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

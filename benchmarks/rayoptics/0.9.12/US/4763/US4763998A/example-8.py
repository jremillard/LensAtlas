"""Zoom lens, 15 elements, 10.44 to 57.57 mm, f/1.2 to 1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.52  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d28
    1: (1.55, 22.841, 17.102, 4.485, 5.925917),
    2: (21.27, 3.121, 2.844, 18.743, 5.929338),
}


def rows(d5, d10, d11, d16, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (172.71, 2.25, 1.80518),  # 1
        (43.6, 8.8, 1.60311),
        (-85.13, 0.15, None),
        (30.91, 3.8, 1.62299),
        (65.49, d5, None),  # 5
        (203.42, 1.2, 1.6968),
        (18.28, 4.3, None),
        (-22.25, 1.05, 1.6968),
        (22.26, 3.2, 1.84666),
        (175.74, d10, None),  # 10
        (0.0, d11, None),
        (4913.99, 3.3, 1.7495),
        (-34.63, 0.15, None),
        (37.25, 6.2, 1.62299),
        (-24.96, 1.18, 1.84666),  # 15
        (-61.95, d16, None),
        (-21.24, 1.2, 1.5927),
        (-480.1, 8.2, None),
        (-449.16, 4.55, 1.713),
        (-26.86, 0.15, None),  # 20
        (47.81, 1.3, 1.84666),
        (19.77, 2.9, None),
        (68.25, 4.2, 1.60311),
        (-42.6, 0.15, None),
        (22.85, 4.2, 1.51633),  # 25
        (360.36, 5.0, None),
        (0.0, 5.0, 1.51633),
        (0.0, d28, None),  # 28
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

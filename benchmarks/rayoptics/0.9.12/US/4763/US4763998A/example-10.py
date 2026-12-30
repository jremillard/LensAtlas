"""Zoom lens, 14 elements, 10.8 to 81.8 mm, f/1.6 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.54  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d28
    1: (1.997, 25.223, 16.787, 5.0, 6.306407),
    2: (26.338, 0.882, 1.036, 20.751, 6.277455),
}


def rows(d5, d10, d11, d16, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (159.99, 2.2, 1.80518),  # 1
        (48.72, 8.0, 1.60311),
        (-106.25, 0.15, None),
        (31.35, 4.3, 1.62299),
        (63.09, d5, None),  # 5
        (-100.99, 1.1, 1.7725),
        (19.74, 4.26, None),
        (-31.02, 1.0, 1.6968),
        (19.71, 4.0, 1.84666),
        (170.54, d10, None),  # 10
        (0.0, d11, None),
        (160.59, 1.2, 1.84666),
        (29.84, 6.0, 1.6935),
        (-35.49, 0.15, None),
        (43.14, 4.0, 1.7725),  # 15
        (-115.44, d16, None),
        (-27.55, 1.2, 1.7725),
        (99.14, 8.15, None),
        (664.99, 4.6, 1.63636),
        (-28.7, 10.93, None),  # 20
        (-487.44, 1.2, 1.84666),
        (24.54, 0.48, None),
        (30.12, 6.0, 1.48749),
        (-26.61, 0.15, None),
        (21.22, 4.3, 1.48749),  # 25
        (-981.01, 5.0, None),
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

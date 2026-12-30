"""Zoom lens, 14 elements, 66.922 to 194.051 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d26
    1: (2.191, 36.355, 10.982, 43.274321),
    2: (24.467, 23.26, 1.8, 43.260367),
    3: (37.535, 0.975, 11.017, 43.215067),
}


def rows(d5, d12, d15, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (127.97, 2.6, 1.78472),  # 1
        (58.416, 6.8, 1.6228),
        (0.0, 0.15, None),
        (86.216, 4.6, 1.62299),
        (0.0, d5, None),  # 5
        (-212.454, 1.7, 1.7432),
        (24.101, 3.4, 1.78472),
        (35.649, 4.0, None),
        (-53.172, 1.6, 1.7725),
        (95.653, 0.64, None),  # 10
        (68.31, 3.2, 1.78472),
        (-233.917, d12, None),
        (117.339, 5.8, 1.51112),
        (-30.722, 2.0, 1.78472),
        (-52.837, d15, None),  # 15
        (0.0, 1.7, None),
        (26.1193, 5.6, 1.51112),
        (470.2221, 1.96, None),
        (-125.9016, 1.6, 1.834),
        (154.9461, 19.99, None),  # 20
        (63.8585, 3.53, 1.51742),
        (-54.7038, 10.92, None),
        (-20.1245, 2.06, 1.7725),
        (-81.2528, 9.3286, None),
        (61.1383, 4.0, 1.51112),  # 25
        (118.953, d26, None),  # 26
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

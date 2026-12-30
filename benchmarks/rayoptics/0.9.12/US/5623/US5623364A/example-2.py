"""Zoom lens, 15 elements, 36.1 to 192.3 mm, f/4.3 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d28, d30
    1: (1.0, 25.1957, 9.6206, 7.0, 40.000969),
    2: (22.3493, 13.9273, 4.1337, 21.2612, 40.000869),
    3: (36.5293, 1.0, 1.0, 35.1912, 40.001175),
}


def rows(d5, d13, d20, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (114.6294, 1.2, 1.80518),  # 1
        (62.2555, 7.5, 1.497),
        (-274.6913, 0.2, None),
        (43.468, 5.565, 1.617),
        (103.3114, d5, None),  # 5
        (93.383, 1.2, 1.804),
        (17.7236, 5.486, None),
        (-37.0482, 1.2, 1.7725),
        (424.6706, 0.2, None),
        (33.4254, 4.531, 1.80518),  # 10
        (-46.5411, 1.413, None),
        (-32.3405, 1.2, 1.7725),
        (83.198, d13, None),
        (0.0, 1.0, None),
        (83.8515, 3.0234, 1.713),  # 15
        (-75.6075, 0.2, None),
        (28.576, 3.908, 1.50378),
        (-123.5224, 2.176, None),
        (-46.435, 1.2, 1.80518),
        (129.9594, d20, None),  # 20
        (97.52, 3.333, 1.74),
        (-69.2242, 1.585, None),
        (34.1597, 1.2, 1.80518),
        (19.3285, 2.717, None),
        (82.7786, 3.07, 1.48749),  # 25
        (-122.8171, 0.729, None),
        (18.9702, 2.492, 1.53996),
        (20.6302, d28, None),
        (585.3164, 14.0, 1.883),
        (311.1316, d30, None),  # 30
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

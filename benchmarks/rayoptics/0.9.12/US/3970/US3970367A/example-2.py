"""Zoom lens, 15 elements, 85 to 300.068 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d17, d26
    1: (2.8572, 81.89398, 10.0, 104.787046),
    2: (55.06863, 16.08068, 23.60195, 104.780613),
    3: (82.8572, 1.89398, 10.0, 104.787047),
}


def rows(d5, d10, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (768.43, 3.0, 1.72151),  # 1
        (135.54, 8.5, 1.58913),
        (-268.23, 0.1, None),
        (112.94, 4.91, 1.58913),
        (312.60436, d5, None),  # 5
        (0.0, 1.5, 1.713),
        (69.033, 5.5, None),
        (-83.735, 1.5, 1.713),
        (69.39, 3.85, 1.80518),
        (-838.68202, d10, None),  # 10
        (148.07, 4.76, 1.58913),
        (-102.58, 0.1, None),
        (125.38, 3.6, 1.58913),
        (-298.46, 0.1, None),
        (130.08, 6.03, 1.58913),  # 15
        (-81.151, 3.0, 1.80518),
        (458.21296, d17, None),
        (-73.716, 3.9, 1.60342),
        (-27.189, 1.4, 1.64),
        (-2064.3, 4.96, None),  # 20
        (22.985, 4.88, 1.58913),
        (36.947, 1.81, None),
        (117.48, 1.6, 1.66892),
        (25.006, 5.84, None),
        (-152.69, 3.5, 1.51112),  # 25
        (-35.19362, d26, None),  # 26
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

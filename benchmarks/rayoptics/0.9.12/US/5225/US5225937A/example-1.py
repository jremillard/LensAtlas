"""Zoom lens, 14 elements, 1 to 7.5 mm, f/2.07 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.11, 2.28, 0.18, 0.6582477),
    2: (1.29, 0.72, 0.56, 0.6647583),
    3: (2.11, 0.34, 0.12, 0.655057),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (8.293, 0.1585, 1.80518),  # 1
        (3.212, 0.7017, 1.51633),
        (-7.244, 0.0226, None),
        (2.643, 0.3735, 1.6968),
        (8.515, d5, None),  # 5
        (5.457, 0.0792, 1.7725),
        (1.046, 0.3327, None),
        (-1.254, 0.0792, 1.6968),
        (1.255, 0.2943, 1.84666),
        (21.076, d10, None),  # 10
        (-2.415, 0.0905, 1.6968),
        (-16.551, d12, None),
        (6.146, 0.3282, 1.65844),
        (-2.31, 0.1698, None),
        (0.0, 0.2264, None),  # 15
        (3.354, 0.3169, 1.62374),
        (-4.677, 0.0949, None),
        (-2.126, 0.1019, 1.84666),
        (-41.309, 0.017, None),
        (2.57, 0.2943, 1.63854),  # 20
        (-7.703, 1.5181, None),
        (102.17, 0.0792, 1.834),
        (1.346, 0.0865, None),
        (4.212, 0.2151, 1.51633),
        (-2.881, 0.017, None),  # 25
        (1.362, 0.2943, 1.57099),
        (-154.621, 0.5659, None),
        (0.0, 0.6791, 1.51633),
        (0.0, d29, None),  # 29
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

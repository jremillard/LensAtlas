"""Zoom lens, 17 elements, 7.72 to 116.38 mm, f/1.8 to 2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.39  # no value depends on it

POSITIONS = {  # d7, d15, d18, d36
    1: (1.5, 61.478, 4.3866, 1.006866),
    2: (43.4336, 13.9118, 10.0193, 1.017485),
    3: (63.0226, 3.3433, 0.9996, 1.062428),
}


def rows(d7, d15, d18, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (-1306.363, 1.5, 1.816),  # 1
        (58.982, 10.92, 1.603),
        (-312.631, 0.5, None),
        (73.414, 8.98, 1.43875),
        (-248.332, 0.5, None),  # 5
        (63.005, 5.82, 1.43875),
        (238.282, d7, None),
        (187.445, 1.5, 1.90366),
        (17.209, 4.05, None),
        (-111.857, 1.5, 1.713),  # 10
        (58.598, 0.5, None),
        (26.872, 3.49, 1.92286),
        (-617.733, 1.38, None),
        (-48.744, 1.5, 1.651),
        (80.507, d15, None),  # 15
        (-25.22, 1.5, 1.51742),
        (40.077, 1.68, 1.92286),
        (81.584, d18, None),
        (0.0, 0.5, None),
        (0.0, 0.8, 1.51633),  # 20
        (0.0, 0.5, None),
        (355.526, 3.34, 1.497),
        (-25.697, 0.5, None),
        (59.839, 2.75, 1.43875),
        (-62.483, 0.5, None),  # 25
        (30.174, 4.22, 1.497),
        (-28.556, 1.5, 1.834),
        (124.014, 1.32, None),
        (16.661, 3.13, 1.43875),
        (56.477, 8.77, None),  # 30
        (16.873, 3.51, 1.72047),
        (9.265, 3.81, None),
        (21.288, 2.38, 1.48749),
        (-47.778, 11.1, None),
        (0.0, 2.7, 1.49782),  # 35
        (0.0, d36, None),  # 36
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

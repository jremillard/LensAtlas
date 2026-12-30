"""Zoom lens, 13 elements, 9.279 to 71.8725 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (1.5, 39.8492, 8.1966, 6.075007),
    2: (23.3128, 18.0317, 5.1359, 9.1425),
    3: (39.8492, 1.5, 8.1493, 6.220658),
}


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (75.5864, 2.0, 1.81264),  # 1
        (46.7543, 6.873, 1.57098),
        (4370.828, 0.1, None),
        (38.394, 4.924, 1.57098),
        (91.3196, d5, None),  # 5
        (102.2782, 1.2, 1.60548),
        (11.0306, 6.2361, None),
        (-25.0051, 1.2, 1.60548),
        (66.222, 0.15, None),
        (24.787, 2.4995, 1.84281),  # 10
        (69.3809, d11, None),
        (0.0, 1.0, None),
        (108.1566, 2.5, 1.6052),
        (-39.08, 4.208, None),
        (16.9122, 2.4997, 1.6052),  # 15
        (-952.9516, 1.0964, None),
        (-38.4452, 1.0, 1.85649),
        (37.0738, d18, None),
        (50.7917, 6.5, 1.6052),
        (-23.3362, 0.1493, None),  # 20
        (21.3274, 6.5, 1.6052),
        (-317.4555, 1.17, None),
        (-22.2303, 1.5, 1.67158),
        (112.3342, 2.0, None),
        (0.0, 5.0, 1.51825),  # 25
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

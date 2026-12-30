"""Zoom lens, 16 elements, 8 to 64 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d10, d12, d30
    1: (1.0304, 26.721, 3.8445, 19.998963),
    2: (18.366, 7.724, 5.504, 20.000934),
    3: (27.789, 3.3, 0.518, 19.993522),
}


def rows(d5, d10, d12, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (83.4999, 1.87, 1.78472),  # 1
        (39.5121, 13.8, 1.62299),
        (-393.4583, 0.15, None),
        (38.6529, 8.2, 1.62041),
        (151.0703, d5, None),  # 5
        (204.0839, 0.9, 1.734),
        (12.9841, 5.0, None),
        (-22.3059, 1.0, 1.72),
        (13.0696, 4.1, 1.80518),
        (-167.896, d10, None),  # 10
        (-18.6243, 1.0, 1.6968),
        (-188.2149, d12, None),
        (-65.9779, 3.4952, 1.51112),
        (-20.4085, 0.15, None),
        (79.0399, 3.5, 1.51742),  # 15
        (-39.7602, 5.0, None),
        (0.0, 1.4, None),
        (39.8039, 3.4, 1.51633),
        (-87.3157, 2.25, None),
        (-21.4971, 1.3542, 1.80518),  # 20
        (-43.0238, 7.4556, None),
        (50.3713, 4.5196, 1.7859),
        (-140.0701, 1.3104, 1.78472),
        (27.3364, 2.8253, None),
        (-2773.1584, 3.0001, 1.51633),  # 25
        (-34.8803, 0.1513, None),
        (92.5212, 4.503, 1.51633),
        (-26.0676, 0.1543, None),
        (21.9704, 2.9769, 1.51454),
        (50.7233, d30, None),  # 30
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

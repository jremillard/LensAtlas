"""Zoom lens, 13 elements, 70.599 to 202.439 mm, f/4.1 to 5.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d23
    1: (3.4404, 16.4234, 41.505352),
    2: (26.947, 8.0716, 52.267507),
    3: (33.572, 2.0628, 70.051192),
}


def rows(d5, d10, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (83.739, 1.875, 1.86074),  # 1
        (53.8424, 7.0, 1.5168),
        (-3445.3237, 0.125, None),
        (120.0309, 4.875, 1.50137),
        (-296.2943, d5, None),  # 5
        (-82.914, 1.375, 1.6516),
        (20.0337, 3.75, 1.86074),
        (37.408, 3.625, None),
        (-43.0096, 1.375, 1.77279),
        (1223.8375, d10, None),  # 10
        (503.8516, 4.0, 1.51823),
        (-36.7397, 0.125, None),
        (106.4352, 4.625, 1.51823),
        (-38.0556, 1.375, 1.79631),
        (-137.0427, 0.375, None),  # 15
        (23.1807, 7.25, 1.5168),
        (-69.6115, 1.375, 1.80458),
        (149.8504, 2.75, None),
        (0.0, 28.921, None),
        (-15.1875, 1.5, 1.80411),  # 20
        (-28.1687, 0.125, None),
        (-194.2505, 3.375, 1.78472),
        (-45.104, d23, None),  # 23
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

"""Zoom lens, 14 elements, 100 to 300 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d23
    1: (5.3645, 38.703, 27.2117, 73.083585),
    2: (47.3645, 19.6554, 4.2593, 73.083563),
    3: (61.3645, 0.6078, 9.3069, 73.083559),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (141.5557, 3.0, 1.80518),  # 1
        (79.69741, 7.0, 1.58913),
        (1799.49036, 0.2, None),
        (109.77155, 5.0, 1.51633),
        (15889.36029, d5, None),  # 5
        (-802.13188, 1.5, 1.6968),
        (50.31003, 3.43431, None),
        (-57.55507, 1.5, 1.6968),
        (46.47856, 3.59112, 1.80518),
        (17995.27833, d10, None),  # 10
        (120.31193, 5.46909, 1.53172),
        (-35.76971, 2.4, 1.80518),
        (-63.69167, d13, None),
        (36.05473, 4.0, 1.61375),
        (73.18103, 1.0, None),  # 15
        (50.464504, 2.5, 1.80518),
        (22.82266, 5.0, 1.64769),
        (65.29793, 37.49417, None),
        (181.98705, 3.5, 1.60311),
        (-134.91768, 2.71899, None),  # 20
        (-29.32542, 1.5, 1.7725),
        (197.58324, 3.85319, 1.64769),
        (-55.54766, d23, None),  # 23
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

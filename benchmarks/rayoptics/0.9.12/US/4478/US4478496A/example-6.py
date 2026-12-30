"""Tele zoom with fixed rear part, 103.8 to 194.63 mm, F/4.5, example 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (1.5, 11.64, 58.582583),
    2: (25.72, 5.91, 58.614252),
    3: (36.5, 1.13, 58.628801),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (108.23, 2.1, 1.80518),  # 1
        (60.41, 7.0, 1.60738),
        (-624.84, 0.15, None),
        (130.14, 3.5, 1.51633),
        (1632.82, d5, None),  # 5
        (-1080.17, 1.8, 1.6968),
        (43.47, 4.22, None),
        (-39.75, 1.8, 1.72916),
        (42.29, 4.0, 1.84666),
        (11821.1, d10, None),  # 10
        (402.41, 6.5, 1.62012),
        (-29.99, 1.7, 1.80518),
        (-47.62, 0.15, None),
        (54.33, 6.7, 1.60562),
        (-48.68, 1.8, 1.84666),  # 15
        (-258.34, 9.99, None),
        (0.0, 44.93, None),
        (112.28, 3.8, 1.56883),
        (-116.32, 15.42, None),
        (-37.29, 2.5, 1.61272),  # 20
        (-170.79, d21, None),  # 21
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

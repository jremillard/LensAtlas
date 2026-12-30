"""Zoom lens, 12 elements, 72.43 to 193.2 mm, f/3.63 to 4.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d22
    1: (1.66, 24.92, 43.858306),
    2: (29.12, 14.46, 48.127834),
    3: (41.74, 1.5, 61.810722),
}


def rows(d3, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (84.247, 2.75, 1.7618),  # 1
        (44.983, 11.22, 1.61484),
        (-317.8, d3, None),
        (-223.978, 1.93, 1.79952),
        (108.014, 2.59, None),  # 5
        (-63.567, 1.7, 1.713),
        (53.561, 1.45, None),
        (51.086, 4.78, 1.78472),
        (-109.47, 1.0, None),
        (-112.818, 2.03, 1.7725),  # 10
        (110.794, d11, None),
        (182.968, 3.97, 1.713),
        (-96.002, 0.1, None),
        (49.847, 7.56, 1.51633),
        (-65.388, 1.88, 1.78472),  # 15
        (151.999, 0.3, None),
        (37.734, 5.2, 1.51633),
        (139.1, 29.41, None),
        (71.29, 6.97, 1.60342),
        (-86.764, 5.09, None),  # 20
        (-26.785, 1.7, 1.7725),
        (-157.126, d22, None),  # 22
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

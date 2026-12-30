"""Zoom lens, 12 elements, 72.45 to 202.64 mm, f/3.63 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d22
    1: (1.5, 23.89, 41.80035),
    2: (30.63, 13.84, 47.28442),
    3: (42.4, 1.39, 66.86914),
}


def rows(d3, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (84.279, 2.58, 1.7618),  # 1
        (45.557, 10.69, 1.61484),
        (-332.467, d3, None),
        (-578.645, 1.93, 1.79952),
        (79.111, 3.05, None),  # 5
        (-51.36, 1.7, 1.713),
        (97.923, 1.45, None),
        (72.884, 4.78, 1.78472),
        (-61.927, 1.3, None),
        (-59.306, 2.03, 1.7725),  # 10
        (134.616, d11, None),
        (-201.483, 3.74, 1.713),
        (-50.506, 0.1, None),
        (57.135, 7.02, 1.51633),
        (-48.734, 1.88, 1.78472),  # 15
        (-2648.602, 0.3, None),
        (28.927, 5.26, 1.51633),
        (60.932, 41.8, None),
        (-18.974, 1.7, 1.7725),
        (-36.121, 0.5, None),  # 20
        (1495.492, 4.3, 1.60342),
        (-54.786, d22, None),  # 22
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

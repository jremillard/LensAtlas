"""Zoom lens, 13 elements, 76.61 to 196.01 mm, f/3.63 to 4.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d23
    1: (1.66, 24.85, 43.64848),
    2: (29.1, 14.77, 46.41695),
    3: (41.72, 1.5, 59.26943),
}


def rows(d3, d10, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (83.791, 2.74, 1.7618),  # 1
        (44.907, 11.18, 1.61484),
        (-332.153, d3, None),
        (-245.866, 1.9, 1.79952),
        (104.662, 3.33, None),  # 5
        (-64.998, 1.55, 1.713),
        (53.723, 1.45, None),
        (51.766, 4.49, 1.80518),
        (-120.489, 1.55, 1.7725),
        (112.072, d10, None),  # 10
        (185.508, 3.47, 1.713),
        (-98.371, 0.02, None),
        (49.147, 7.09, 1.51633),
        (-65.532, 1.88, 1.7847),
        (138.949, 0.3, None),  # 15
        (36.586, 4.92, 1.51633),
        (160.651, 29.41, None),
        (78.472, 5.04, 1.60717),
        (-81.828, 5.1, None),
        (-25.74, 1.7, 1.7725),  # 20
        (-425.4833, 1.2, None),
        (597.165, 3.0, 1.60717),
        (-257.886, d23, None),  # 23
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

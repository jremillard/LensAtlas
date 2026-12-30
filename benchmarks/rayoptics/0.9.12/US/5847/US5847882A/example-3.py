"""Zoom lens, 15 elements, 1 to 20.05 mm, f/1.85 to 3.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d14, d15, d20, d23, d31
    1: (0.22, 5.95, 1.76, 0.54, 2.54, 1.904819),
    2: (4.59, 1.58, 0.79, 2.93, 1.12, 1.924442),
    3: (5.82, 0.35, 0.52, 1.74, 2.59, 1.906202),
}


def rows(d6, d14, d15, d20, d23, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (15.447, 0.3, 1.846659),  # 1
        (7.375, 0.23, None),
        (10.645, 0.84, 1.603112),
        (-36.5, 0.05, None),
        (5.434, 1.05, 1.603112),  # 5
        (53.752, d6, None),
        (36.191, 0.15, 1.882997),
        (1.718, 0.5, None),
        (-5.552, 0.15, 1.834),
        (3.669, 0.27, None),  # 10
        (3.494, 0.62, 1.846659),
        (-3.68, 0.04, None),
        (-3.363, 0.17, 1.785896),
        (15.751, d14, None),
        (0.0, d15, None),  # 15
        (14.991, 0.68, 1.583126),
        (-4.832, 0.05, None),
        (7.603, 0.93, 1.719995),
        (-2.73, 0.25, 1.846659),
        (-10.068, d20, None),  # 20
        (-4.381, 0.17, 1.603112),
        (2.53, 0.5, 1.846659),
        (3.871, d23, None),
        (12.568, 0.82, 1.583126),
        (-4.243, 0.05, None),  # 25
        (3.627, 0.17, 1.846659),
        (2.027, 0.12, None),
        (2.151, 0.87, 1.51533),
        (-32.087, 0.5, None),
        (0.0, 1.08, 1.51633),  # 30
        (0.0, d31, None),  # 31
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

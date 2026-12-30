"""Zoom lens, 14 elements, 100 to 282.4 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20, d25, d27
    1: (157.1584, 4.463, 1.6896, 121.081506),
    2: (42.28, 28.4556, 48.2642, 121.094076),
    3: (2.6409, 50.7707, 91.5814, 121.112216),
}


def rows(d10, d20, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (514.92, 16.88, 1.60311),  # 1
        (-19390.45, 0.56, None),
        (272.87, 7.17, 1.804),
        (80.69, 33.01, None),
        (1189.57, 17.25, 1.63636),  # 5
        (-224.96, 2.9, None),
        (-201.8, 5.24, 1.816),
        (345.64, 4.61, None),
        (133.81, 11.41, 1.80518),
        (249.78, d10, None),  # 10
        (153.5, 12.68, 1.7725),
        (1331.37, 8.25, None),
        (103.31, 14.68, 1.713),
        (305.88, 0.48, None),
        (94.69, 12.04, 1.60311),  # 15
        (199.18, 5.39, None),
        (4262.77, 10.78, 1.84666),
        (64.24, 10.78, None),
        (292.13, 12.04, 1.7495),
        (-173.38, d20, None),  # 20
        (-347.64, 11.67, 1.60342),
        (-181.94, 6.73, 1.79952),
        (250.16, 3.72, None),
        (290.86, 9.44, 1.6398),
        (-290.86, d25, None),  # 25
        (1622.02, 6.08, 1.48749),
        (-1622.02, d27, None),  # 27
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

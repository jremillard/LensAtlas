"""Zoom lens, 13 elements, 100 to 283.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20, d25
    1: (144.2, 5.09, 123.663526),
    2: (39.04, 18.61, 177.773301),
    3: (2.53, 31.3, 228.599945),
}


def rows(d10, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (495.87, 15.2, 1.60311),  # 1
        (-38187.12, 0.52, None),
        (249.74, 6.65, 1.804),
        (75.16, 30.53, None),
        (967.89, 15.67, 1.63636),  # 5
        (-208.45, 3.47, None),
        (-186.58, 4.86, 1.816),
        (316.15, 4.14, None),
        (124.36, 10.02, 1.80518),
        (230.15, d10, None),  # 10
        (138.09, 13.1, 1.7725),
        (1176.37, 7.43, None),
        (92.8, 12.45, 1.713),
        (274.72, 0.43, None),
        (85.39, 11.13, 1.60311),  # 15
        (177.61, 4.86, None),
        (2691.12, 8.77, 1.84666),
        (58.45, 10.33, None),
        (275.05, 11.35, 1.7495),
        (-153.55, d20, None),  # 20
        (-513.47, 6.56, 1.60342),
        (-129.83, 5.09, 1.79952),
        (199.9, 7.75, None),
        (219.88, 8.81, 1.6398),
        (-401.32, d25, None),  # 25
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

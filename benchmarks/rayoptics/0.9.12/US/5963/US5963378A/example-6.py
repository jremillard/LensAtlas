"""Zoom lens, 13 elements, 1 to 10 mm, f/1.65 to 2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d19, d27
    1: (0.15, 4.67, 2.38, 0.672698),
    2: (3.67, 1.16, 1.78, 1.251908),
    3: (4.66, 0.17, 2.38, 0.562935),
}


def rows(d5, d13, d19, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (10.434, 0.2, 1.84666),  # 1
        (5.187, 0.83, 1.603112),
        (-33.724, 0.03, None),
        (4.111, 0.47, 1.721995),
        (7.644, d5, None),  # 5
        (5.489, 0.1, 1.882997),
        (1.156, 0.52, None),
        (-2.623, 0.1, 1.882997),
        (7.551, 0.12, None),
        (3.512, 0.42, 1.84666),  # 10
        (-3.829, 0.04, None),
        (-3.023, 0.1, 1.772499),
        (-5.204, d13, None),
        (0.0, 0.33, None),
        (14.873, 0.13, 1.603112),  # 15
        (2.725, 0.5, None),
        (3.742, 0.92, 1.60342),
        (-3.099, 0.15, 1.834807),
        (-4.747, d19, None),
        (10.079, 0.15, 1.84666),  # 20
        (2.618, 0.75, 1.48749),
        (-7.647, 0.02, None),
        (3.948, 0.62, 1.51633),
        (-6.353, 0.67, None),
        (0.0, 0.42, 1.51633),  # 25
        (0.0, 4.0, 1.60342),
        (0.0, d27, None),  # 27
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

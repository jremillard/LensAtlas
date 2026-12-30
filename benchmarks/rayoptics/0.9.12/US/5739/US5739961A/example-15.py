"""Zoom lens, 13 elements, 1 to 12.39 mm, f/1.85 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d13, d20, d27
    1: (0.17, 4.62, 2.26, 0.9055905),
    2: (2.75, 2.04, 1.09, 2.075064),
    3: (4.47, 0.33, 1.83, 1.337687),
}


def rows(d7, d13, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-18.112, 0.26, 1.84666),  # 1
        (5.282, 1.58, 1.51742),
        (-12.525, 0.04, None),
        (14.996, 0.77, 1.60342),
        (-16.458, 0.04, None),  # 5
        (5.051, 0.9, 1.60342),
        (-126.345, d7, None),
        (6.555, 0.17, 1.7725),
        (1.101, 0.62, None),
        (-2.133, 0.15, 1.6968),  # 10
        (2.712, 0.07, None),
        (2.489, 0.43, 1.84666),
        (-20.147, d13, None),
        (0.0, 0.33, None),
        (5.804, 0.65, 1.63854),  # 15
        (-6.142, 0.03, None),
        (3.68, 0.7, 1.56732),
        (-45.57, 0.34, None),
        (-4.691, 0.17, 1.69895),
        (6.231, d20, None),  # 20
        (3.769, 0.17, 1.84666),
        (1.9, 0.85, 1.51633),
        (-5.85, 0.03, None),
        (6.587, 0.54, 1.51633),
        (-9.411, 1.09, None),  # 25
        (0.0, 1.09, 1.51633),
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

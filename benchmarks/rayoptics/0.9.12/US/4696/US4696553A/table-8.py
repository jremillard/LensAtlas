"""Zoom lens, 14 elements, 1 to 5.99 mm, f/1.4 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d14, d29
    1: (0.11, 0.37, 0.58, 1.82, 0.3717676),
    2: (1.2, 0.78, 0.17, 0.96, 1.233665),
    3: (2.12, 0.77, 0.18, 0.25, 1.934543),
}


def rows(d5, d10, d12, d14, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (8.513, 0.23, 1.84666),  # 1
        (3.826, 0.77, 1.51633),
        (-7.757, 0.01, None),
        (2.56, 0.36, 1.60311),
        (5.411, d5, None),  # 5
        (3.854, 0.1, 1.883),
        (1.259, 0.52, None),
        (-1.532, 0.1, 1.63854),
        (1.134, 0.36, 1.84666),
        (-23.334, d10, None),  # 10
        (-1.079, 0.1, 1.6968),
        (-1.766, d12, None),
        (22.064, 0.14, 1.60311),
        (6.474, d14, None),
        (0.0, 0.02, None),  # 15
        (6.823, 0.5, 1.6968),
        (-3.161, 0.02, None),
        (3.266, 0.36, 1.60311),
        (-55.644, 0.25, None),
        (-2.706, 0.12, 1.84666),  # 20
        (-9.724, 0.02, None),
        (2.779, 0.45, 1.6968),
        (-12.375, 0.58, None),
        (2.53, 0.12, 1.80518),
        (1.176, 0.48, None),  # 25
        (2.021, 0.32, 1.6968),
        (25.408, 0.64, None),
        (0.0, 0.55, 1.51633),
        (0.0, d29, None),  # 29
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

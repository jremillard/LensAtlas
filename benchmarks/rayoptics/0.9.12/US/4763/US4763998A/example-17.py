"""Zoom lens, 15 elements, 1 to 7.61 mm, f/1.45 to 1.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.051  # no value depends on it

POSITIONS = {  # d5, d10, d15, d28
    1: (0.1087, 4.6037, 0.4469, 0.5898587),
    2: (1.3979, 2.7635, 0.998, 0.5933976),
    3: (2.2957, 0.8401, 2.0235, 0.568365),
}


def rows(d5, d10, d15, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (8.4913, 0.2063, 1.80518),  # 1
        (3.5392, 0.6876, 1.60311),
        (-347.8193, 0.0129, None),
        (3.969, 0.5501, 1.6968),
        (35.4997, d5, None),  # 5
        (24.8261, 0.0945, 1.7725),
        (1.7915, 0.4003, None),
        (-2.4276, 0.0859, 1.7725),
        (1.6691, 0.3868, 1.84666),
        (8.8759, d10, None),  # 10
        (29.253, 0.1203, 1.84666),
        (3.2585, 0.7735, 1.6935),
        (-3.259, 0.0129, None),
        (3.4123, 0.4297, 1.7725),
        (142.4386, d15, None),  # 15
        (0.0, 0.34, None),
        (-2.2712, 0.1031, 1.6968),
        (117.67, 0.4788, None),
        (-5.0501, 0.3868, 1.68893),
        (-2.1241, 1.2921, None),  # 20
        (-12.0468, 0.0859, 1.84666),
        (2.0094, 0.0452, None),
        (3.4921, 0.3438, 1.48749),
        (-1.8264, 0.0129, None),
        (1.8865, 0.3868, 1.48749),  # 25
        (-17.7691, 0.4297, None),
        (0.0, 0.5157, 1.51633),
        (0.0, d28, None),  # 28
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

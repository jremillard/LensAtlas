"""Zoom lens, 8 elements, 36 to 68 mm, f/3.95 to 7.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (9.23, 10.803097),
    2: (5.84, 22.873671),
    3: (3.53, 38.430866),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (17.201, 2.03, 1.67003),  # 1
        (37.105, 1.23, None),
        (-15.691, 0.8, 1.7725),
        (-125.886, 2.53, None),
        (-696.293, 0.8, 1.834),  # 5
        (12.401, 3.1, 1.56883),
        (-19.478, 0.2, None),
        (23.322, 2.73, 1.5168),
        (-18.118, d9, None),
        (-316.241, 3.35, 1.5927),  # 10
        (-14.946, 1.03, None),
        (-15.737, 1.2, 1.7725),
        (-285.375, 3.14, None),
        (-12.43, 1.3, 1.7725),
        (-47.86, d15, None),  # 15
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

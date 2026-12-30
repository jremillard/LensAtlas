"""Reproduction lens, 9 elements, 146.1 to 113.3 mm, f/12.3 to 9.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16, d18
    1: (0.12, 19.76, 40.0, 13.72881),
    2: (19.06, 18.23, 22.59, 13.90812),
}


def rows(d4, d12, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (16.36, 3.3, 1.6129),  # 1
        (-100.72, 1.12, 1.85),
        (18.36, 1.81, None),
        (0.0, d4, None),
        (23.88, 7.2, 1.5173),  # 5
        (-41.35, 2.37, 1.8335),
        (-89.1, 1.18, None),
        (79.63, 2.97, 1.6204),
        (307.26, 3.46, None),
        (30.31, 6.42, 1.5927),  # 10
        (-22.72, 2.17, 1.85),
        (34.71, d12, None),
        (-15.15, 4.68, 1.7292),
        (-46.4, 8.0, None),
        (249.73, 5.36, 1.7006),  # 15
        (-87.25, d16, None),
        (0.0, 3.0, 1.5168),
        (0.0, d18, None),  # 18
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
print(json.dumps(out))

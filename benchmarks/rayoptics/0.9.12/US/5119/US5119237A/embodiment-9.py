"""Zoom lens, 10 elements, 6.18 to 34.919 mm, f/2 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d9, d10, d15, d23
    1: (1.0, 17.753, 11.661, 1.0, 1.373807),
    2: (11.168, 7.585, 7.626, 5.035, 1.373785),
    3: (17.753, 1.0, 1.5, 11.161, 1.373893),
}


def rows(d4, d9, d10, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (23.798, 1.2, 1.84666),  # 1
        (18.4494, 0.12, None),
        (19.1669, 3.7, 1.72916),
        (129.3407, d4, None),
        (74.982, 0.9, 1.834),  # 5
        (7.9166, 2.69, None),
        (-13.544, 0.8, 1.62606),
        (9.8227, 3.2, 1.80518),
        (-27.6825, d9, None),
        (0.0, d10, None),  # 10
        (14.8485, 2.6, 1.7859),
        (-59.1678, 0.15, None),
        (15.8224, 3.8, 1.60311),
        (-11.586, 0.8, 1.84666),
        (20.6356, d15, None),  # 15
        (12.4862, 1.0, 1.68893),
        (7.3928, 0.72, None),
        (14.0765, 2.3, 1.80518),
        (-66.8817, 4.525, None),
        (0.0, 3.5, 1.54771),  # 20
        (0.0, 1.0, None),
        (0.0, 0.6, 1.51633),
        (0.0, d23, None),  # 23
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

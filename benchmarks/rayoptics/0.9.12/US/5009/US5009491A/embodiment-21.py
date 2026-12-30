"""Zoom lens, 11 elements, 10.26 to 29.4 mm, f/0.97 to 1.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.51  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (30.485, 2.0, 0.9987774),
    2: (15.008, 10.228, 0.9989465),
    3: (2.4, 29.437, 0.998767),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (489.893, 1.2, 1.7725),  # 1
        (62.201, 1.51, None),
        (-85.507, 1.3, 1.7725),
        (23.453, 2.95, 1.84666),
        (73.005, d5, None),  # 5
        (138.167, 2.65, 1.7725),
        (-58.835, 0.1, None),
        (34.214, 1.2, 1.84666),
        (15.614, 5.6, 1.7725),
        (-557.653, d10, None),  # 10
        (0.0, 1.5, None),
        (11.178, 5.2, 1.7725),
        (11.4, 2.9, None),
        (-31.463, 1.6, 1.7552),
        (10.153, 2.5, None),  # 15
        (0.0, 2.15, 1.7725),
        (-17.64, 0.1, None),
        (15.164, 3.3, 1.7725),
        (-28.822, 2.9, None),
        (0.0, 4.9, 1.56883),  # 20
        (0.0, d21, None),  # 21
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

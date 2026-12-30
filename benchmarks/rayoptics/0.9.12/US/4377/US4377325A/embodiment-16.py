"""Zoom lens, 9 elements, 103.47 to 193 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d9, d15
    1: (5.166, 32.565, 5.851, 96.992824),
    2: (23.766, 13.965, 24.451, 96.969363),
    3: (36.166, 1.565, 36.851, 96.826579),
}


def rows(d3, d6, d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (92.369, 5.18, 1.641),  # 1
        (-124.044, 2.09, 1.61293),
        (319.244, d3, None),
        (-79.057, 1.8, 1.6825),
        (31.23, 4.0, 1.80518),  # 5
        (76.086, d6, None),
        (116.231, 1.89, 1.74077),
        (30.798, 7.5, 1.697),
        (-82.003, d9, None),
        (65.384, 6.4, 1.6583),  # 10
        (560.402, 9.47, None),
        (-58.027, 3.65, 1.57135),
        (82.065, 4.5, None),
        (-76.837, 4.5, 1.6583),
        (-41.224, d15, None),  # 15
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

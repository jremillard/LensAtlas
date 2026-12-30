"""Zoom lens, 11 elements, 100 to 195 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d22
    1: (76.15, 87.292708),
    2: (24.38, 115.926601),
    3: (0.49, 141.690323),
}


def rows(d6, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (160.739, 4.27, 1.834),  # 1
        (57.389, 14.27, None),
        (-562.548, 3.05, 1.50048),
        (243.04, 3.17, None),
        (81.441, 7.56, 1.80518),  # 5
        (182.353, d6, None),
        (75.91, 6.95, 1.6968),
        (355.164, 0.12, None),
        (46.506, 6.71, 1.72916),
        (100.679, 0.12, None),  # 10
        (50.31, 4.88, 1.51633),
        (73.459, 4.31, None),
        (168.928, 6.16, 1.80518),
        (31.337, 9.28, None),
        (64.957, 6.05, 1.58913),  # 15
        (1698.41, 7.24, None),
        (2605.318, 4.88, 1.5927),
        (-49.246, 1.78, None),
        (-46.725, 2.68, 1.6968),
        (43.836, 1.44, None),  # 20
        (49.137, 5.49, 1.64),
        (-259.493, d22, None),  # 22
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

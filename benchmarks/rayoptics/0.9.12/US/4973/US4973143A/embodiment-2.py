"""Zoom lens, 8 elements, 7.5 to 21 mm, f/2.8 to 3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.39  # no value depends on it

POSITIONS = {  # d6, d7, d17
    1: (37.736, 8.996, 9.171413),
    2: (15.325, 6.291, 11.87656),
    3: (2.0, 1.0, 17.16709),
}


def rows(d6, d7, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (26.3057, 2.0, 1.6968),  # 1
        (14.02, 5.0, None),
        (77.3397, 1.2, 1.6968),
        (18.5807, 1.1912, None),
        (15.0373, 3.0, 1.69895),  # 5
        (23.0339, d6, None),
        (0.0, d7, None),
        (9.1606, 3.714, 1.6968),
        (31.8439, 0.6508, None),
        (13.8934, 3.8284, 1.6968),  # 10
        (39.7805, 1.5, None),
        (-9.6488, 2.6875, 1.74077),
        (8.0819, 1.5, None),
        (210.5635, 2.4101, 1.6968),
        (-15.5752, 0.1624, None),  # 15
        (11.3543, 2.0, 1.6968),
        (-177.4587, d17, None),  # 17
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

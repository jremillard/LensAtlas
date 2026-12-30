"""Zoom lens, 9 elements, 2.23 to 4.46 mm, f/1.45 to 1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.11  # no value depends on it

POSITIONS = {  # d8, d9, d19, d21
    1: (11.21, 6.39, 3.06, -0.006107),
    2: (5.33, 4.03, 5.42, -0.008689),
    3: (3.56, 1.67, 7.78, -0.004922),
}


def rows(d8, d9, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (17.82, 1.0, 1.804),  # 1
        (6.16, 4.12, None),
        (-75.43, 2.0, 1.804),
        (13.1, 1.36, None),
        (136.78, 2.0, 1.71299),  # 5
        (9.21, 0.55, None),
        (10.24, 2.0, 1.84665),
        (40.9, d8, None),
        (0.0, d9, None),
        (17.51, 2.18, 1.804),  # 10
        (-29.62, 0.42, None),
        (8.92, 2.73, 1.62041),
        (59.98, 0.63, None),
        (-25.08, 3.0, 1.84665),
        (7.28, 0.43, None),  # 15
        (13.47, 2.93, 1.62041),
        (-19.72, 1.5, None),
        (14.1, 1.73, 1.69679),
        (-36.39, d19, None),
        (0.0, 3.32, 1.5168),  # 20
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

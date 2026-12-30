"""Zoom lens, 16 elements, 25.5 to 124 mm, f/3.8 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d19, d28
    1: (1.0, 11.328, 26.532, 39.97413),
    2: (9.993, 6.959, 15.013, 51.20186),
    3: (30.52, 3.333, 3.717, 57.2837),
    4: (35.169, 0.292, 0.5, 67.34683),
}


def rows(d6, d14, d19, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (142.69, 3.0, 1.805),  # 1
        (46.13, 0.4, None),
        (46.01, 13.33, 1.487),
        (-487.79, 0.1, None),
        (44.75, 6.94, 1.806),  # 5
        (145.88, d6, None),
        (106.19, 2.0, 1.847),
        (-73.61, 1.5, 1.834),
        (12.93, 5.26, None),
        (-49.58, 2.0, 1.835),  # 10
        (39.03, 0.2, None),
        (21.94, 14.07, 1.717),
        (-13.02, 2.0, 1.806),
        (584.71, d14, None),
        (0.0, 2.05, None),  # 15
        (31.39, 1.5, 1.805),
        (23.71, 1.58, None),
        (31.06, 4.55, 1.487),
        (-51.85, d19, None),
        (43.25, 6.0, 1.487),  # 20
        (-70.85, 0.2, None),
        (27.36, 10.0, 1.487),
        (-43.76, 2.0, 1.541),
        (23.42, 2.0, None),
        (45.83, 2.05, 1.786),  # 25
        (16.77, 11.0, 1.511),
        (-18.3, 2.0, 1.806),
        (-52.02, d28, None),  # 28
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))

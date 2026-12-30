"""Zoom lens, 20 elements, 9.08 to 149.78 mm, f/1.99 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.45  # no value depends on it

POSITIONS = {  # d7, d15, d18, d39
    1: (0.96, 52.29, 2.45, 10.379862),
    2: (35.05, 14.16, 6.49, 10.370981),
    3: (50.4, 3.72, 1.58, 10.36769),
}


def rows(d7, d15, d18, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (-1500.0, 2.35, 1.80517),  # 1
        (83.0, 12.71, 1.48749),
        (-180.55, 7.01, None),
        (100.1, 7.22, 1.61772),
        (-1650.0, 0.12, None),  # 5
        (59.44, 6.35, 1.74319),
        (170.8, d7, None),
        (101.3, 0.82, 1.8348),
        (14.21, 4.71, None),
        (-114.5, 0.82, 1.80609),  # 10
        (29.08, 2.99, None),
        (22.9, 4.87, 1.84665),
        (-36.14, 0.29, None),
        (-29.7, 0.82, 1.834),
        (46.5, d15, None),  # 15
        (-24.93, 0.82, 1.79951),
        (27.5, 3.42, 1.84665),
        (-1230.0, d18, None),
        (0.0, 3.2, None),
        (-141.0, 4.31, 1.51454),  # 20
        (-29.3, 0.12, None),
        (74.1, 4.63, 1.51454),
        (-74.1, 0.19, None),
        (46.0, 7.62, 1.48749),
        (-34.56, 2.0, 1.80609),  # 25
        (505.0, 9.43, None),
        (335.5, 4.55, 1.5168),
        (-47.0, 11.74, None),
        (30.4, 6.45, 1.53172),
        (-30.4, 1.3, 1.834),  # 30
        (23.8, 2.38, None),
        (56.77, 6.37, 1.48749),
        (-18.5, 1.3, 1.79951),
        (-66.05, 0.2, None),
        (68.9, 5.43, 1.51824),  # 35
        (-25.1, 0.0, None),
        (0.0, 33.0, 1.58266),
        (0.0, 13.2, 1.51633),
        (0.0, d39, None),  # 39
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

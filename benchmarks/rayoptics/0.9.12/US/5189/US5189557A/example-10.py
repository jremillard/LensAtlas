"""Zoom lens, 18 elements, 36 to 341.58 mm, f/3.4 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20, d23, d30, d33
    1: (2.18, 36.29, 3.37, 18.99, 12.43, 45.71659),
    2: (48.03, 14.01, 15.13, 7.23, 18.41, 62.01686),
    3: (72.18, 3.29, 20.31, 2.05, 2.17, 88.93847),
}


def rows(d6, d14, d20, d23, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (151.044, 3.0, 1.834),  # 1
        (76.268, 0.9, None),
        (76.46, 9.0, 1.497),
        (-473.959, 0.2, None),
        (73.349, 6.8, 1.497),  # 5
        (611.904, d6, None),
        (1637.251, 1.9, 1.83481),
        (30.503, 6.4, None),
        (-83.258, 1.5, 1.804),
        (83.835, 1.0, None),  # 10
        (50.059, 5.5, 1.84666),
        (-50.42, 0.4, None),
        (-48.545, 1.5, 1.804),
        (76.57, d14, None),
        (0.0, 1.0, None),  # 15
        (79.39, 3.3, 1.60311),
        (-77.548, 0.2, None),
        (33.819, 5.2, 1.48749),
        (-60.779, 1.5, 1.84666),
        (206.673, d20, None),  # 20
        (-48.747, 1.5, 1.70154),
        (33.439, 3.8, 1.84666),
        (318.34, d23, None),
        (-92.85, 3.6, 1.5725),
        (-34.735, 0.2, None),  # 25
        (134.683, 3.5, 1.56384),
        (-85.098, 0.2, None),
        (43.341, 7.0, 1.497),
        (-32.777, 1.8, 1.834),
        (529.326, d30, None),  # 30
        (124.35, 3.2, 1.72825),
        (-98.534, 1.5, 1.804),
        (46.183, d33, None),  # 33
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

"""Camera lens, 11 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11, d12, d18
    1: (1e10, 3.0, 23.696, 21.181, 6.14),
    2: (261.08, 14.072, 12.61, 9.706, 17.619),
    3: (164.28, 23.705, 3.0, 1.0, 26.321),
}


def rows(d6, d11, d12, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (110.81, 3.92, 1.64),  # 1
        (-199.157, 0.1, None),
        (41.882, 1.87, 1.80518),
        (24.928, 0.58, None),
        (25.365, 7.0, 1.6425),  # 5
        (324.383, d6, None),
        (-217.441, 1.2, 1.81554),
        (42.461, 1.26, None),
        (94.675, 1.2, 1.62041),
        (24.672, 3.85, 1.84666),  # 10
        (46.121, d11, None),
        (0.0, d12, None),
        (-96.958, 3.0, 1.744),
        (-45.359, 0.1, None),
        (48.636, 6.28, 1.744),  # 15
        (-37.075, 0.1, None),
        (-36.187, 3.27, 1.6727),
        (35.195, d18, None),
        (-32.224, 4.05, 1.883),
        (-55.438, 0.15, None),  # 20
        (149.632, 3.78, 1.803),
        (-79.849, 65.308707, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))

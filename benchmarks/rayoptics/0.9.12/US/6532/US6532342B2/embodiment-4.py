"""Zoom lens, 8 elements, 111.6 to 117 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d9, d14
    1: (1e10, 6.06, 16.84, 78.72268),
    2: (5894.25, 7.03, 15.87, 78.72268),
    3: (859.17, 13.26, 9.64, 78.72269),
}


def rows(d6, d9, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (126.294, 6.8, 1.43875),  # 1
        (-126.294, 2.11, None),
        (43.641, 9.3, 1.618),
        (-259.602, 0.52, None),
        (-171.674, 2.76, 1.64831),  # 5
        (87.189, d6, None),
        (-99.555, 4.2, 1.84666),
        (-49.411, 2.0, 1.51742),
        (36.085, d9, None),
        (-59.794, 1.5, 1.69895),  # 10
        (103.384, 5.63, 1.804),
        (-73.112, 0.2, None),
        (-482.842, 4.14, 1.804),
        (-75.925, d14, None),  # 14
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

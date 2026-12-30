"""Zoom lens, 9 elements, 36 to 68 mm, f/3.62 to 5.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d18
    1: (27.81068, 9.12937, 44.776155),
    2: (12.47948, 13.42177, 55.81934),
    3: (2.00008, 9.64957, 70.062637),
}


def rows(d6, d11, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (43.1721, 1.7, 1.7481),  # 1
        (18.7358, 9.0, None),
        (-1028.3813, 1.2, 1.7481),
        (58.6589, 0.5, None),
        (28.5391, 3.6, 1.79504),  # 5
        (61.5275, d6, None),
        (34.2399, 4.0, 1.6516),
        (-23.8972, 1.0, 1.60342),
        (300.7253, 1.0, None),
        (18.1228, 1.0, 1.75692),  # 10
        (15.5482, d11, None),
        (0.0, 0.2, None),
        (18.7977, 4.0, 1.7495),
        (45.2035, 1.5, None),
        (-292.0245, 6.0, 1.72825),  # 15
        (18.1901, 2.0, None),
        (40.3435, 4.5, 1.717),
        (-63.6092, d18, None),  # 18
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

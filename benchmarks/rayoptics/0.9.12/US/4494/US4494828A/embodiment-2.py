"""Zoom lens, 13 elements, 36 to 97 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20, d24
    1: (0.6, 18.0, 10.0, 37.26966),
    2: (9.261, 9.479, 8.3, 47.49023),
    3: (17.393, 2.401, 7.1, 55.76603),
}


def rows(d5, d15, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (100.0, 1.7, 1.80518),  # 1
        (41.322, 7.5, 1.6968),
        (250.3, 0.1, None),
        (43.852, 4.5, 1.6968),
        (176.326, d5, None),  # 5
        (67.412, 1.3, 1.67),
        (14.963, 5.9, None),
        (-231.857, 1.0, 1.67),
        (31.696, 0.1, None),
        (21.783, 3.3, 1.80518),  # 10
        (214.482, 1.923, None),
        (-34.066, 1.0, 1.67),
        (83.105, 0.1, None),
        (60.002, 2.0, 1.744),
        (93.246, d15, None),  # 15
        (-812.018, 2.5, 1.62135),
        (-32.614, 0.15, None),
        (17.818, 6.0, 1.50137),
        (-23.326, 4.0, 1.80741),
        (63.062, d20, None),  # 20
        (356.557, 4.0, 1.6783),
        (-23.366, 5.8, None),
        (-14.626, 1.5, 1.8075),
        (-23.999, d24, None),  # 24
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

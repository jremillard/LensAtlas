"""Zoom lens, 6 elements, 39.5 to 40.55 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d13
    1: (376.85, 0.83, -0.008472956),
    2: (262.27, 3.6, -0.001317525),
    3: (204.98, 6.38, -0.001907326),
}


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (21.12, 3.3, 1.80401),  # 1
        (47.768, 0.1, None),
        (12.298, 4.0, 1.79013),
        (27.536, 1.1, 1.79192),
        (8.301, 10.35, None),  # 5
        (-9.781, 1.7, 1.81265),
        (-14.596, 0.2, None),
        (-51.466, 3.16, 1.7762),
        (-15.429, d9, None),
        (-104.497, 2.5, 1.60548),  # 10
        (-55.749, 24.38, None),
        (0.0, 0.7, 1.51825),
        (0.0, d13, None),  # 13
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
lens = build(table, distance=distance)
out["m_1"] = abs(magnification(lens))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))

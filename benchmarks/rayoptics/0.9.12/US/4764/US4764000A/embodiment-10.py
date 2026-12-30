"""Camera lens, 10 elements, 100 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d14, d20
    1: (1e10, 6.0, 22.0, 37.443923),
    2: (258.9, 13.39, 14.62, 74.343391),
    3: (161.6, 27.66, 0.35, 99.271249),
}


def rows(d8, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (342.425, 3.7, 1.58913),  # 1
        (-151.492, 0.15, None),
        (36.925, 5.5, 1.6968),
        (170.158, 0.15, None),
        (28.844, 5.3, 1.72),  # 5
        (160.89, 0.35, None),
        (233.478, 2.5, 1.80741),
        (21.069, d8, None),
        (-194.459, 1.5, 1.7725),
        (62.842, 8.0, None),  # 10
        (-34.816, 3.5, 1.67339),
        (-23.916, 1.56, None),
        (-21.561, 3.0, 1.7725),
        (-26.074, d14, None),
        (-25.404, 2.5, 1.80741),  # 15
        (-39.307, 0.15, None),
        (-73.144, 3.5, 1.5168),
        (-31.941, 0.15, None),
        (65.787, 3.0, 1.5168),
        (607.223, d20, None),  # 20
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
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))

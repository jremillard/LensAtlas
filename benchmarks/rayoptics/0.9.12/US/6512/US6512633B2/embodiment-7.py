"""Macro lens with image stabilizer, 7 elements, 40 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14
    1: (1e10, 2.486, 0.388, 31.2759),
    2: (107.13, 6.191, 6.5, 43.7693),
    3: (64.8428, 6.81, 16.03, 52.4905),
}


def rows(d6, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (208.559, 1.864, 1.72),  # 1
        (-96.372, 0.117, None),
        (16.39, 2.33, 1.7725),
        (49.174, 0.621, None),
        (110.993, 2.641, 1.60342),  # 5
        (13.248, d6, None),
        (0.0, 2.486, None),
        (-11.707, 2.019, 1.67339),
        (-40.328, 2.68, 1.713),
        (-15.2, 0.117, None),  # 10
        (207.65, 2.563, 1.7725),
        (-37.081, d12, None),
        (25.091, 1.398, 1.5168),
        (21.175, d14, None),  # 14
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

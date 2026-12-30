"""Camera lens, 9 elements, 51.25 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d14
    1: (1e10, 7.5599, 0.83),
    2: (83.692, 5.3326, 53.2742),
}


def rows(d8, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-46.5229, 1.7, 1.74077),  # 1
        (-92.1781, 0.14, None),
        (43.8548, 3.399, 1.83481),
        (-113.7258, 0.4, None),
        (24.1658, 2.694, 1.83481),  # 5
        (41.0233, 0.84, None),
        (94.3732, 1.15, 1.57501),
        (16.2732, d8, None),
        (0.0, 4.385, None),
        (-13.3928, 1.45, 1.69895),  # 10
        (-517.0778, 4.094, 1.7725),
        (-18.2778, 0.298, None),
        (-102.601, 2.382, 1.83481),
        (-35.3916, d14, None),
        (-57.9973, 5.5, 1.58144),  # 15
        (-20.9649, 0.554, None),
        (-20.6841, 1.9, 1.834),
        (-35.4807, 38.500582, None),  # 18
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
print(json.dumps(out))

"""Telephoto lens, 14 elements, 180 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d17, d18, d23, d28
    1: (1e10, 2.69, 19.4, 18.77, 28.9, 67.722316),
    2: (244.836, 20.59, 1.5, 1.5, 46.17, 67.692432),
    3: (246.301, 20.59, 1.5, 1.5, 42.78, 67.722312),
}


def rows(d12, d17, d18, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (304.816, 4.29, 1.48749),  # 1
        (-185.124, 0.2, None),
        (126.044, 7.44, 1.497),
        (-89.603, 2.15, None),
        (-80.808, 2.7, 1.801),  # 5
        (-506.338, 0.2, None),
        (80.402, 4.63, 1.497),
        (359.596, 5.83, None),
        (51.039, 2.9, 1.80518),
        (40.198, 1.36, None),  # 10
        (52.901, 6.13, 1.48749),
        (-180.408, d12, None),
        (-242.79, 1.8, 1.883),
        (38.024, 5.57, None),
        (-64.352, 1.6, 1.48749),  # 15
        (42.112, 5.08, 1.84666),
        (-1388.605, d17, None),
        (0.0, d18, None),
        (35.581, 6.5, 1.762),
        (0.0, 0.15, None),  # 20
        (87.733, 6.5, 1.497),
        (-47.307, 2.0, 1.5927),
        (23.569, d23, None),
        (0.0, 11.36, None),
        (-30.318, 3.0, 1.834),  # 25
        (-42.248, 0.15, None),
        (112.95, 6.5, 1.48749),
        (-62.27, d28, None),  # 28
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

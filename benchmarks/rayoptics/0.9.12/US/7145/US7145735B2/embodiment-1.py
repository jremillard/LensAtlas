"""Macro lens, 14 elements, 180 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d13, d18, d19, d24, d29
    1: (1e10, 0.28, 20.34, 34.28, 17.14, 67.665),
    2: (415.93, 10.9, 9.72, 23.81, 27.62, 67.665),
    3: (248.39, 19.08, 1.54, 5.23, 46.19, 67.665),
}


def rows(d13, d18, d19, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (260.038, 6.0, 1.51633),  # 1
        (-112.322, 0.2, None),
        (94.925, 5.61, 1.497),
        (-452.442, 2.15, None),
        (-134.846, 2.7, 1.834),  # 5
        (759.65, 0.2, None),
        (96.4, 4.5, 1.497),
        (293.895, 21.78, None),
        (57.808, 2.5, 1.84666),
        (40.674, 0.81, None),  # 10
        (48.558, 5.59, 1.60311),
        (-202.644, 2.0, None),
        (0.0, d13, None),
        (-543.534, 1.8, 1.83481),
        (37.688, 3.7, None),  # 15
        (-71.688, 1.6, 1.66672),
        (34.428, 4.15, 1.84666),
        (1298.215, d18, None),
        (0.0, d19, None),
        (93.163, 2.8, 1.7725),  # 20
        (-3659.44, 0.15, None),
        (75.307, 5.5, 1.713),
        (-56.399, 2.0, 1.60342),
        (43.279, d24, None),
        (0.0, 11.36, None),  # 25
        (-35.806, 3.0, 1.84666),
        (-41.979, 0.15, None),
        (89.44, 4.0, 1.713),
        (1749.209, d29, None),  # 29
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
out["m2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
out["m3"] = magnification(lens)
print(json.dumps(out))

"""Telephoto lens, 17 elements, 103 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d17, d18, d24
    1: (1e10, 2.22, 26.02, 31.12, 2.79),
    2: (218.56, 10.05, 18.18, 20.01, 13.91),
    3: (112.35, 25.86, 2.38, 1.5, 32.42),
}


def rows(d11, d17, d18, d24):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.65, None),  # 1
        (280.506, 3.86, 1.90366),
        (-155.521, 0.18, None),
        (90.445, 4.98, 1.618),
        (-428.051, 0.72, None),  # 5
        (-168.375, 1.76, 1.85478),
        (49.135, 0.16, None),
        (50.643, 4.33, 1.59282),
        (-3862.73, 0.16, None),
        (47.252, 3.14, 1.76385),  # 10
        (168.899, d11, None),
        (-3318.61, 1.1, 1.713),
        (37.46, 2.85, None),
        (2814.658, 1.0, 1.54814),
        (35.083, 0.5, None),  # 15
        (36.82, 2.77, 1.94595),
        (71.909, d17, None),
        (0.0, d18, None),
        (118.625, 3.76, 1.76385),
        (-72.671, 0.2, None),  # 20
        (94.57, 4.31, 1.497),
        (-55.657, 0.02, None),
        (-55.917, 1.1, 1.85478),
        (-202.945, d24, None),
        (293.527, 2.05, 1.80809),  # 25
        (-142.811, 1.33, 1.83481),
        (41.657, 6.12, None),
        (40.751, 10.6, 1.53172),
        (-58.201, 1.7, 1.90366),
        (-339.901, 9.7, None),  # 30
        (-186.072, 1.91, 1.80518),
        (-86.876, 17.95, None),
        (-54.071, 1.81, 1.883),
        (389.203, 15.14, None),  # 34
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
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))

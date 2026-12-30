"""Telephoto lens, 16 elements, 778.44 mm, f/5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d16, d19, d24
    1: (1e10, 69.27, 1.0, 54.46),
    2: (506.04, 8.17, 106.56, 10.0),
}


def rows(d16, d19, d24):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (580.0, 6.0, 1.51633),  # 1
        (1000.0, 1.0, None),
        (239.25, 15.38, 1.43387),
        (-1020.527, 50.0, None),
        (158.349, 14.99, 1.43387),  # 5
        (-1414.545, 0.86, None),
        (-802.141, 4.45, 1.804),
        (348.886, 1.0, None),
        (89.605, 14.2, 1.497),
        (232.381, 1.0, None),  # 10
        (110.039, 5.0, 1.651),
        (68.461, 111.6, None),
        (0.0, 0.0, None),
        (75.237, 3.71, 1.68893),
        (118.008, 2.0, 1.883),  # 15
        (55.673, d16, None),
        (58.154, 1.9, 1.90366),
        (53.343, 5.46, 1.497),
        (-291.57, d19, None),
        (57.951, 2.75, 1.8081),  # 20
        (180.26, 1.62, 1.7725),
        (33.084, 1.94, None),
        (-1220.867, 1.57, 1.741),
        (70.625, d24, None),
        (56.298, 3.3, 1.60562),  # 25
        (61.864, 53.61, None),
        (181.266, 10.28, 1.65412),
        (-60.671, 2.0, 1.8081),
        (-118.632, 48.66, None),  # 29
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
print(json.dumps(out))

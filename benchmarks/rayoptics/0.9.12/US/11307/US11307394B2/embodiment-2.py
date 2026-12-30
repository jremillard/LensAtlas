"""Telephoto lens, 17 elements, 489.05 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d14, d17, d20
    1: (1e10, 42.04, 2.0, 20.93),
    2: (688.74, 2.0, 60.97, 2.0),
}


def rows(d14, d17, d20):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (361.237, 11.98, 1.53172),  # 1
        (-478.352, 71.15, None),
        (161.758, 15.0, 1.43387),
        (-253.462, 0.3, None),
        (-241.916, 3.7, 1.738),  # 5
        (290.01, 15.0, None),
        (79.837, 11.49, 1.43387),
        (252.638, 1.0, None),
        (65.134, 4.9, 1.738),
        (55.888, 42.63, None),  # 10
        (83.643, 5.16, 1.8081),
        (151.357, 2.5, 1.7432),
        (58.796, 10.68, None),
        (0.0, d14, None),
        (65.625, 1.8, 1.85478),  # 15
        (50.38, 5.86, 1.59522),
        (3014.152, d17, None),
        (284.209, 2.0, 1.883),
        (39.9, 3.65, 1.5927),
        (88.228, d20, None),  # 20
        (126.917, 4.71, 1.85478),
        (-54.977, 1.61, 1.6516),
        (40.679, 5.12, None),
        (-59.231, 1.5, 1.834),
        (139.826, 2.99, None),  # 25
        (94.214, 6.17, 1.6134),
        (-73.087, 16.19, None),
        (104.598, 10.98, 1.673),
        (-42.14, 1.8, 1.8081),
        (-154.278, 86.24, None),  # 30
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

"""Camera lens, 10 elements, 85 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d18
    1: (1e10, 17.7992, 1.1997),
    2: (837.59, 7.4554, 11.5435),
}


def rows(d8, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (82.1305, 4.6, 1.603),  # 1
        (142.2969, 0.1, None),
        (50.1028, 9.6, 1.59319),
        (180.9466, 0.1, None),
        (43.2464, 7.0, 1.79631),  # 5
        (50.6525, 4.0, None),
        (85.0525, 2.4, 1.71736),
        (29.0685, d8, None),
        (39.2512, 4.8, 1.80454),
        (198.2455, 2.5, None),  # 10
        (-126.0081, 2.0, 1.6727),
        (36.9324, 4.0, None),
        (0.0, 4.0, None),
        (-36.6878, 1.8, 1.68893),
        (158.8503, 8.0, 1.86994),  # 15
        (-46.1165, 0.1, None),
        (84.9089, 4.0, 1.78797),
        (-151.1095, d18, None),
        (-177.6658, 2.0, 1.7481),
        (-150.9493, 38.1199, None),  # 20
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

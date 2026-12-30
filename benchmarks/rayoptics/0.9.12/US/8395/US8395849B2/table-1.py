"""Camera lens, 9 elements, 40 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d14
    1: (1e10, 12.4231, 2.1725),
    2: (80.382, 12.1244, 16.5637),
    3: (40.405, 12.0004, 30.9649),
}


def rows(d4, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (26.1179, 3.35, 1.80518),  # 1
        (38.5567, 0.3, None),
        (28.309, 1.85, 1.744),
        (12.414, d4, None),
        (36.7256, 6.1, 1.7725),  # 5
        (-15.6437, 1.5, 1.54814),
        (214.8756, 3.0, None),
        (0.0, 3.0, None),
        (-21.4651, 1.4, 1.74077),
        (62.7506, 1.7, None),  # 10
        (-68.6301, 3.3, 1.6516),
        (-21.4842, 0.24, None),
        (102.3954, 3.9, 1.741),
        (-32.9686, d14, None),
        (-203.3365, 1.6, 1.7725),  # 15
        (25.9553, 0.8, None),
        (27.2693, 4.7, 1.54814),
        (-59.241, 38.498266, None),  # 18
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

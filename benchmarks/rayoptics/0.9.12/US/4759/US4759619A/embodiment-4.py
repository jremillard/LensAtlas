"""Wide-angle lens, 10 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d19
    1: (1e10, 36.098, 182.388497),
    2: (988.993192, 24.361, 194.064873),
}


def rows(d4, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (392.924, 18.59, 1.618),  # 1
        (982.308, 0.585, None),
        (119.36, 8.22, 1.6968),
        (66.364, d4, None),
        (160.037, 6.029, 1.6968),  # 5
        (58.671, 24.39, None),
        (360.852, 28.327, 1.70055),
        (-414.858, 5.478, None),
        (146.388, 4.878, 1.7725),
        (60.568, 10.21, None),  # 10
        (84.759, 35.429, 1.62012),
        (-145.13, 13.302, None),
        (300.042, 8.098, 1.80518),
        (111.728, 10.732, None),
        (-135.383, 13.659, 1.6),  # 15
        (-65.542, 0.585, None),
        (678.366, 5.024, 1.80518),
        (168.536, 19.512, 1.6),
        (-191.708, d19, None),  # 19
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
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))

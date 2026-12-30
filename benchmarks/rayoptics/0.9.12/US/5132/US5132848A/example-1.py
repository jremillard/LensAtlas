"""Video lens, 13 elements, 1 to 2.95 mm, f/1.85 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d17, d24
    1: (5.19, 0.29, 1.55, 1.044),
    2: (1.43, 0.97, 0.87, 1.7274),
    3: (0.48, 1.65, 0.19, 2.403),
}


def rows(d8, d13, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (51.693, 0.446, 1.80518),  # 1
        (-51.693, 0.038, None),
        (6.644, 0.233, 1.7725),
        (1.987, 1.165, None),
        (-57.959, 0.233, 1.7725),  # 5
        (3.352, 0.058, None),
        (2.79, 0.543, 1.80518),
        (6.158, d8, None),
        (94.944, 0.135, 1.7495),
        (2.98, 0.543, 1.58913),  # 10
        (-4.381, 0.029, None),
        (2.798, 0.485, 1.51633),
        (-18.658, d13, None),
        (0.0, 0.388, None),
        (-3.775, 0.349, 1.64769),  # 15
        (-1.789, 0.135, 1.6968),
        (6.016, d17, None),
        (-42.762, 0.349, 1.6968),
        (-3.736, 0.029, None),
        (4.642, 0.776, 1.58913),  # 20
        (-1.585, 0.194, 1.80518),
        (-3.185, 0.776, None),
        (0.0, 1.165, 1.51633),
        (0.0, d24, None),  # 24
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

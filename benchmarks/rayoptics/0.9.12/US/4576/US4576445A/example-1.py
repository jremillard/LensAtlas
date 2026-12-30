"""Zoom lens, 17 elements, 36 to 101.999 mm, f/3.36 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d29
    1: (0.378, 15.236, 7.566, 46.929804),
    2: (9.622, 8.495, 5.063, 56.17482),
    3: (17.933, 3.81, 1.438, 64.483925),
}


def rows(d5, d12, d15, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (95.772, 1.1, 1.86074),  # 1
        (49.0, 5.9, 1.56384),
        (-8000.0, 0.2, None),
        (37.46, 5.2, 1.61025),
        (202.222, d5, None),  # 5
        (162.0, 0.9, 1.79631),
        (17.08, 4.3, None),
        (-800.0, 3.5, 1.7847),
        (-23.0, 0.9, 1.78797),
        (67.5, 1.2, None),  # 10
        (27.5, 1.6, 1.7847),
        (39.227, d12, None),
        (-19.85, 1.0, 1.6968),
        (28.96, 3.8, 1.79631),
        (-47.254, d15, None),  # 15
        (84.552, 3.0, 1.62041),
        (-69.613, 0.2, None),
        (68.528, 5.5, 1.60729),
        (-23.93, 0.9, 1.79504),
        (-72.251, 0.2, None),  # 20
        (36.118, 5.1, 1.62041),
        (-434.489, 6.3, None),
        (-138.0, 4.8, 1.79631),
        (25.051, 2.4, None),
        (191.183, 2.5, 1.4645),  # 25
        (-41.895, 0.2, None),
        (37.5, 5.9, 1.51118),
        (-21.535, 1.0, 1.79668),
        (-118.497, d29, None),  # 29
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

"""Zoom lens, 11 elements, 38.8 to 110.5 mm, f/4.1 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9, d15, d21
    1: (1.9829, 3.763, 4.1545, 14.9653, 10.014459),
    2: (15.169, 6.2747, 1.6429, 1.7792, 51.854562),
}


def rows(d4, d7, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (38.7385, 1.633, 1.80518),  # 1
        (21.3035, 0.628, None),
        (21.0319, 3.893, 1.6228),
        (-341.0792, d4, None),
        (-51.9442, 1.256, 1.77279),  # 5
        (17.0448, 2.888, 1.7552),
        (-133.8779, d7, None),
        (-19.9515, 1.256, 1.77279),
        (-151.1844, d9, None),
        (0.0, 1.884, None),  # 10
        (89.4983, 2.009, 1.62041),
        (-28.8833, 0.126, None),
        (44.5675, 3.391, 1.5186),
        (-11.5129, 1.507, 1.80518),
        (-20.3434, d15, None),  # 15
        (-54.3667, 3.14, 1.80518),
        (-21.7045, 0.628, None),
        (-48.6549, 1.507, 1.84042),
        (-141.6808, 4.144, None),
        (-14.7784, 1.507, 1.77279),  # 20
        (-280.6453, d21, None),  # 21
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
print(json.dumps(out))

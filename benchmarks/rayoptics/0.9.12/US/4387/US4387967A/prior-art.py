"""Zoom lens, 13 elements, 33 to 8.74 mm, f/1.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.44  # no value depends on it

POSITIONS = {  # d6, d12, d14, d27
    1: (17.7, 0.8, 8.3, 12.287925),
    2: (0.7, 17.0, 9.1, 12.242367),
}


def rows(d6, d12, d14, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (78.512, 1.5, 1.80518),  # 1
        (33.152, 1.5, None),
        (38.724, 6.2, 1.6405),
        (0.0, 0.1, None),
        (26.281, 6.9, 1.6405),  # 5
        (169.775, d6, None),
        (123.964, 1.0, 1.6405),
        (9.026, 4.4, None),
        (-30.992, 0.9, 1.56873),
        (22.881, 0.6, None),  # 10
        (17.214, 2.2, 1.80518),
        (39.676, d12, None),
        (50.653, 3.2, 1.7003),
        (-62.704, d14, None),
        (0.0, 7.0, 1.62588),  # 15
        (0.0, 3.5, None),
        (15.872, 2.0, 1.6405),
        (36.085, 0.1, None),
        (30.865, 3.3, 1.62135),
        (155.809, 1.1, None),  # 20
        (-22.817, 3.0, 1.74),
        (16.622, 1.6, None),
        (36.602, 0.8, 1.6727),
        (24.764, 2.8, 1.6779),
        (-17.259, 0.1, None),  # 25
        (16.271, 3.5, 1.6405),
        (685.641, d27, None),  # 27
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
print(json.dumps(out))

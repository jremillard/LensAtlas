"""Zoom lens, 17 elements, 7.72 to 116.37 mm, f/1.83 to 2.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.39  # no value depends on it

POSITIONS = {  # d7, d15, d18, d36
    1: (1.5018, 58.3388, 1.3712, 1.004528),
    2: (39.2885, 14.3392, 7.5889, 1.031196),
    3: (56.9863, 3.2344, 0.9869, 1.029675),
}


def rows(d7, d15, d18, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (624.428, 1.49, 1.8044),  # 1
        (67.11, 9.99, 1.603),
        (-549.116, 0.5, None),
        (82.949, 7.95, 1.43875),
        (-469.282, 0.5, None),  # 5
        (56.552, 6.52, 1.43875),
        (212.76, d7, None),
        (84.088, 1.5, 1.90366),
        (19.009, 3.56, None),
        (-852.817, 1.5, 1.713),  # 10
        (27.202, 0.5, None),
        (21.459, 3.65, 1.92286),
        (391.905, 2.13, None),
        (-27.469, 1.5, 1.6779),
        (62.406, d15, None),  # 15
        (-24.606, 1.5, 1.51742),
        (37.679, 1.73, 1.92286),
        (75.113, d18, None),
        (0.0, 0.8, 1.51633),
        (0.0, 0.5, None),  # 20
        (0.0, 0.89, None),
        (422.97, 3.55, 1.497),
        (-25.264, 0.5, None),
        (67.778, 2.72, 1.43875),
        (-54.771, 0.5, None),  # 25
        (32.1, 4.16, 1.497),
        (-28.537, 1.5, 1.834),
        (185.88, 1.23, None),
        (17.232, 3.37, 1.43875),
        (58.559, 9.93, None),  # 30
        (18.863, 3.19, 1.72047),
        (9.483, 6.1, None),
        (13.34, 3.55, 1.48749),
        (-57.498, 11.1, None),
        (0.0, 2.7, 1.49782),  # 35
        (0.0, d36, None),  # 36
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

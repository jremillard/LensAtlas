"""Zoom lens, 10 elements, 6.15 to 17.5 mm, f/2 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d20, d22
    1: (2.3, 18.09, 1.93, -0.000842),
    2: (9.0, 6.77, 6.55, -0.004438),
    3: (8.78, 1.8, 11.74, -0.002027),
}


def rows(d4, d10, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (48.543, 1.4, 1.80518),  # 1
        (32.536, 0.0, None),
        (32.536, 2.59, 1.6968),
        (-520.912, d4, None),
        (17.833, 1.0, 1.7725),  # 5
        (5.742, 2.89, None),
        (-15.626, 0.9, 1.7725),
        (24.61, 0.54, None),
        (14.675, 2.3, 1.84666),
        (-238.854, d10, None),  # 10
        (-187.185, 1.84, 1.6968),
        (-20.008, 0.1, None),
        (13.745, 3.1, 1.7725),
        (-145.272, 0.36, None),
        (-26.752, 1.0, 1.84666),  # 15
        (28.172, 2.2, None),
        (19.509, 3.5, 1.80518),
        (9.719, 0.37, None),
        (14.255, 2.2, 1.7725),
        (-17.484, d20, None),  # 20
        (0.0, 16.2, 1.49782),
        (0.0, d22, None),  # 22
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

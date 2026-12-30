"""Zoom lens, 19 elements, 72 to 194 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d24, d35
    1: (1.5, 42.425, 20.366, 2.178, 59.576051),
    2: (28.601, 15.324, 18.953, 3.591, 59.579049),
    3: (42.325, 1.6, 20.366, 2.178, 59.578947),
}


def rows(d5, d13, d19, d24, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (178.078, 2.0, 1.90265),  # 1
        (73.996, 6.617, 1.49782),
        (-564.697, 0.1, None),
        (71.981, 5.6, 1.59319),
        (2343.373, d5, None),  # 5
        (47.782, 1.8, 1.788),
        (25.884, 7.135, None),
        (-108.971, 1.5, 1.49782),
        (63.887, 0.1, None),
        (37.944, 3.083, 1.84666),  # 10
        (78.524, 5.319, None),
        (-44.727, 1.5, 1.49782),
        (-281.406, d13, None),
        (144.229, 4.021, 1.83481),
        (-111.276, 2.973, None),  # 15
        (51.013, 4.926, 1.49782),
        (-67.533, 1.5, 1.90265),
        (460.289, 1.693, None),
        (0.0, d19, None),
        (65.537, 1.5, 1.85),  # 20
        (29.987, 4.817, 1.49782),
        (-80.046, 0.1, None),
        (39.393, 3.001, 1.804),
        (193.758, d24, None),
        (433.935, 1.2, 1.6779),  # 25
        (31.976, 5.081, None),
        (-69.618, 3.0, 1.84666),
        (-24.786, 1.2, 1.65844),
        (50.83, 1.188, None),
        (1082.567, 1.2, 2.001),  # 30
        (75.612, 3.92, None),
        (211.114, 3.326, 1.59319),
        (-65.646, 7.655, None),
        (56.787, 4.218, 1.59319),
        (-1113.419, d35, None),  # 35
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

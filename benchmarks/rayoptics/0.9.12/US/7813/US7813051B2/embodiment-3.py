"""Zoom lens, 20 elements, 25.75 to 340.01 mm, f/3.6 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d22, d29, d35
    1: (1.5, 34.51, 8.6, 2.75, 39.915911),
    2: (51.94, 14.84, 5.16, 6.79, 61.80633),
    3: (83.84, 3.0, 1.86, 5.18, 71.780992),
}


def rows(d6, d14, d22, d29, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (150.426, 2.8, 1.834),  # 1
        (73.856, 0.1, None),
        (72.557, 10.0, 1.497),
        (-498.431, 0.1, None),
        (70.555, 8.4, 1.497),  # 5
        (300.621, d6, None),
        (41.758, 1.3, 1.804),
        (21.44, 4.4, None),
        (198.799, 1.2, 1.788),
        (20.146, 7.0, 1.72151),  # 10
        (79.145, 2.7, None),
        (-28.646, 1.2, 1.7725),
        (26.899, 3.5, 1.80518),
        (-932.936, d14, None),
        (28.891, 3.6, 1.60311),  # 15
        (-70.068, 0.1, None),
        (50.337, 3.5, 1.497),
        (-35.49, 1.2, 1.85026),
        (-573.267, 2.0, None),
        (-35.977, 1.2, 1.7432),  # 20
        (20.806, 3.2, 1.7495),
        (122.185, d22, None),
        (1230.81, 5.4, 1.53113),
        (-28.521, 0.2, None),
        (60.897, 2.9, 1.618),  # 25
        (-136.558, 0.1, None),
        (27.44, 6.7, 1.48749),
        (-27.871, 1.2, 1.801),
        (127.43, d29, None),
        (-87.512, 1.2, 1.804),  # 30
        (36.923, 5.3, None),
        (1651.831, 1.2, 1.8044),
        (28.689, 0.1, None),
        (27.424, 4.9, 1.6668),
        (-44.982, d35, None),  # 35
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

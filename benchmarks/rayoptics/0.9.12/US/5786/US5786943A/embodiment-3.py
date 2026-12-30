"""Zoom lens, 14 elements, 6.18 to 87.5 mm, f/1.2 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (0.96, 40.07, 4.45, 0.0),
    2: (30.27, 5.07, 10.13, 0.0),
    3: (38.87, 5.84, 0.77, 0.0),
}


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (109.125, 2.0, 1.80518),  # 1
        (46.966, 10.8, 1.62041),
        (-400.0, 0.1, None),
        (45.57, 5.8, 1.72916),
        (152.064, d5, None),  # 5
        (77.586, 1.3, 1.804),
        (13.25, 5.7, None),
        (-17.75, 1.4, 1.6968),
        (17.75, 3.2, 1.84666),
        (-218.7, d10, None),  # 10
        (-27.17, 1.4, 1.6968),
        (-249.207, d12, None),
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.8, None),  # 15
        (69.476, 5.9, 1.72916),
        (-26.478, 0.14, None),
        (38.9, 3.9, 1.58913),
        (-71.301, 2.05, None),
        (-23.37, 1.3, 1.84666),  # 20
        (-139.0, 0.1, None),
        (24.913, 3.9, 1.58913),
        (170.4, 11.27, None),
        (0.0, 2.5, 1.51633),
        (-28.852, 0.1, None),  # 25
        (19.08, 1.2, 1.834),
        (8.6, 0.95, None),
        (13.0, 3.3, 1.56384),
        (-62.49, 8.36, None),
        (0.0, 3.5, 1.49782),  # 30
        (0.0, d31, None),  # 31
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

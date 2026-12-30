"""Zoom lens, 14 elements, 6.18 to 87.49 mm, f/1.2 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (0.96, 40.01, 4.77, 0.0),
    2: (30.4, 4.99, 10.34, 0.0),
    3: (39.03, 5.93, 0.77, 0.0),
}


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (111.4, 2.0, 1.80518),  # 1
        (47.0, 11.4, 1.62041),
        (-301.001, 0.1, None),
        (45.1, 5.5, 1.6968),
        (151.47, d5, None),  # 5
        (77.48, 1.3, 1.804),
        (13.31, 5.76, None),
        (-17.929, 1.4, 1.6968),
        (17.929, 3.2, 1.84666),
        (-202.5, d10, None),  # 10
        (-27.3, 1.4, 1.6968),
        (-258.52, d12, None),
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.8, None),  # 15
        (64.7, 5.9, 1.72916),
        (-27.06, 0.14, None),
        (39.866, 3.8, 1.58913),
        (-70.16, 2.2, None),
        (-23.0, 1.3, 1.84666),  # 20
        (-138.296, 0.1, None),
        (22.8, 3.9, 1.58913),
        (121.492, 10.44, None),
        (0.0, 2.5, 1.51633),
        (-30.398, 0.1, None),  # 25
        (19.175, 1.2, 1.834),
        (8.6, 1.0, None),
        (13.12, 3.2, 1.56384),
        (-59.633, 8.6, None),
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

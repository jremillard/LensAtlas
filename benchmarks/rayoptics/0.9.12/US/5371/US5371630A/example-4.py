"""Zoom lens, 13 elements, 5 to 60.2 mm, f/1.2 to 1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d11, d13, d29
    1: (0.8, 25.6, 1.17, 4.05),
    2: (18.44, 4.26, 4.87, 4.05),
    3: (23.39, 3.19, 0.99, 4.05),
}


def rows(d5, d11, d13, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (47.986, 1.3, 1.84666),  # 1
        (27.127, 6.83, 1.60311),
        (765.866, 0.1, None),
        (25.85, 4.81, 1.6968),
        (67.734, d5, None),  # 5
        (30.071, 1.0, 1.804),
        (6.429, 4.3, None),
        (-25.071, 1.0, 1.7725),
        (18.029, 0.1, None),
        (12.833, 3.86, 1.84666),  # 10
        (41.059, d11, None),
        (-22.846, 1.0, 1.629),
        (94.284, d13, None),
        (-106.893, 3.35, 1.7725),
        (-14.818, 0.1, None),  # 15
        (22.964, 2.73, 1.7725),
        (-60.808, 1.22, None),
        (-24.397, 1.0, 1.84666),
        (-80.177, 1.2, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 11.85, None),
        (10.065, 2.5, 1.49),
        (-75.67, 0.1, None),
        (23.028, 0.8, 1.84666),
        (7.307, 1.0, None),  # 25
        (13.944, 1.55, 1.7725),
        (-70.581, 1.9, None),
        (0.0, 4.7, 1.51633),
        (0.0, d29, None),  # 29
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

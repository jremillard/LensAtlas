"""Zoom lens, 13 elements, 13 to 65 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.65  # no value depends on it

POSITIONS = {  # d5, d11, d13, d28
    1: (1.45, 58.12, 2.0, 0.0),
    2: (33.49, 19.66, 8.42, 0.0),
    3: (51.92, 7.45, 2.21, 0.0),
}


def rows(d5, d11, d13, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (151.158, 2.0, 1.84666),  # 1
        (74.166, 10.65, 1.62041),
        (-2128.924, 0.15, None),
        (74.515, 7.22, 1.7725),
        (232.291, d5, None),  # 5
        (129.555, 1.8, 1.804),
        (18.82, 8.58, None),
        (-72.695, 1.5, 1.7725),
        (60.596, 0.77, None),
        (36.112, 7.0, 1.84666),  # 10
        (1176.891, d11, None),
        (-32.277, 1.8, 1.60311),
        (-71.012, d13, None),
        (0.0, 1.85, None),
        (84.665, 4.01, 1.84666),  # 15
        (-47.999, 0.68, None),
        (-33.976, 1.8, 1.8044),
        (36.37, 1.14, None),
        (103.966, 5.08, 1.62041),
        (-49.834, 17.87, None),  # 20
        (56.361, 7.29, 1.48749),
        (-39.626, 0.1, None),
        (56.308, 2.0, 1.84666),
        (23.872, 2.87, None),
        (28.101, 6.53, 1.62041),  # 25
        (-94.625, 18.5, None),
        (0.0, 46.2, 1.51633),
        (0.0, d28, None),  # 28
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

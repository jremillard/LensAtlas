"""Zoom lens, 19 elements, 81.6 to 392 mm, f/4.59 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d20, d22, d28, d33
    1: (6.027, 38.421, 9.884, 39.081, 17.135, 64.549685),
    2: (41.419, 16.139, 18.1, 10.416, 17.511, 71.51425),
    3: (47.116, 2.0, 16.2, 2.0, 17.879, 89.909706),
}


def rows(d7, d15, d20, d22, d28, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (335.544, 2.5, 1.85026),  # 1
        (93.505, 7.996, 1.49782),
        (-1086.225, 0.1, None),
        (96.595, 7.149, 1.49782),
        (2728.493, 0.1, None),  # 5
        (88.859, 7.036, 1.49782),
        (1101.814, d7, None),
        (1028.718, 3.605, 1.84666),
        (-72.545, 2.0, 1.618),
        (54.82, 2.862, None),  # 10
        (-227.525, 2.0, 1.72916),
        (40.357, 3.253, 1.80809),
        (150.185, 2.893, None),
        (-53.892, 2.0, 1.83481),
        (136.842, d15, None),  # 15
        (141.465, 4.145, 1.72916),
        (-67.855, 0.2, None),
        (128.206, 4.357, 1.49782),
        (-60.471, 2.0, 2.00069),
        (-168.761, d20, None),  # 20
        (-75.436, 2.0, 1.72916),
        (-170.623, d22, None),
        (0.0, 2.0, None),
        (39.72, 3.23, 1.49782),
        (107.621, 4.538, None),  # 25
        (84.859, 4.75, 1.51742),
        (-54.303, 2.0, 1.72825),
        (-156.848, d28, None),
        (125.494, 2.0, 1.816),
        (20.977, 4.948, 1.62004),  # 30
        (-39.213, 2.487, None),
        (-30.042, 2.0, 1.883),
        (-376.111, d33, None),  # 33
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

"""Zoom lens, 20 elements, 72 to 194 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d27, d32, d37
    1: (4.814, 47.355, 3.926, 12.456, 56.927134),
    2: (35.125, 17.044, 5.676, 10.707, 56.92344),
    3: (50.498, 1.672, 3.926, 12.456, 56.924155),
}


def rows(d5, d13, d27, d32, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (139.529, 2.0, 2.001),  # 1
        (87.331, 8.531, 1.49782),
        (0.0, 0.1, None),
        (98.713, 7.17, 1.59319),
        (4788.062, d5, None),  # 5
        (47.272, 1.8, 1.816),
        (28.661, 7.698, None),
        (-127.65, 1.5, 1.59319),
        (81.617, 0.1, None),
        (43.647, 4.153, 1.84666),  # 10
        (112.228, 4.379, None),
        (-60.267, 1.5, 1.59319),
        (996.568, d13, None),
        (0.0, 1.7, None),
        (1313.986, 3.652, 1.83481),  # 15
        (-99.184, 0.1, None),
        (52.552, 6.119, 1.49782),
        (-205.871, 2.0, None),
        (-66.093, 1.8, 1.85026),
        (322.065, 20.079, None),  # 20
        (-1005.585, 4.958, 1.83481),
        (-58.031, 0.2, None),
        (69.847, 7.276, 1.59319),
        (-54.714, 1.8, 2.001),
        (-1246.69, 0.1, None),  # 25
        (60.822, 3.713, 1.59319),
        (401.969, d27, None),
        (5863.376, 1.2, 1.72825),
        (45.703, 1.11, None),
        (85.476, 5.129, 1.84666),  # 30
        (-39.17, 1.2, 1.72916),
        (34.852, d32, None),
        (527.827, 1.8, 1.83481),
        (71.283, 1.618, None),
        (53.168, 7.555, 1.83481),  # 35
        (-39.888, 1.8, 2.00069),
        (-208.656, d37, None),  # 37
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

"""Zoom lens, 20 elements, 14.01 to 168.1 mm, f/1.59 to 1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 0.7  # no value depends on it

POSITIONS = {  # d8, d15, d22, d24, d37
    1: (4.514, 114.725, 2.5, 3.494, 49.96728),
    2: (21.087, 91.306, 5.283, 7.557, 49.96988),
    3: (42.752, 57.455, 6.573, 18.453, 49.97958),
    4: (63.494, 24.882, 2.5, 34.357, 49.9905),
    5: (68.574, 11.398, 2.5, 42.761, 49.99305),
    6: (70.888, 4.087, 2.5, 47.757, 49.99524),
}


def rows(d8, d15, d22, d24, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (1386.2, 4.0, 1.80518),  # 1
        (140.28, 5.0, None),
        (151.28, 20.5, 1.5924),
        (-1605.3, 0.2, None),
        (191.1, 16.3, 1.6968),  # 5
        (-999.99, 0.2, None),
        (129.93, 9.4, 1.713),
        (409.06, d8, None),
        (321.75, 1.5, 1.713),
        (53.347, 8.5, None),  # 10
        (-82.829, 1.5, 1.713),
        (69.351, 6.8, None),
        (-66.853, 1.5, 1.6968),
        (57.022, 8.3, 1.80518),
        (-170.02, d15, None),  # 15
        (-292.46, 4.5, 1.62299),
        (-98.975, 0.2, None),
        (2649.5, 2.0, 1.80518),
        (62.132, 10.5, 1.62299),
        (-137.14, 0.2, None),  # 20
        (99.771, 7.5, 1.62299),
        (-819.17, d22, None),
        (275.45, 6.3, 1.5924),
        (-151.64, d24, None),
        (0.0, 6.5, None),  # 25
        (-53.921, 2.0, 1.80235),
        (20.864, 9.0, 1.80518),
        (-1019.6, 2.0, 1.7335),
        (312.2, 31.0, None),
        (-58.732, 2.0, 1.84666),  # 30
        (60.26, 1.0, None),
        (62.802, 11.5, 1.48749),
        (-30.031, 0.2, None),
        (105.83, 6.5, 1.51633),
        (-94.96, 0.2, None),  # 35
        (46.24, 6.0, 1.51633),
        (235.34, d37, None),  # 37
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
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
print(json.dumps(out))

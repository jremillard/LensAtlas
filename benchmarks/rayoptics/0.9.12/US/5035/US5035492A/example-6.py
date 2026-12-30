"""Zoom lens, 10 elements, 36.2 to 68 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d19
    1: (41.88, 1.1, 37.789049),
    2: (18.34, 7.83, 37.790965),
    3: (2.0, 16.61, 37.78827),
}


def rows(d7, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (89.074, 2.0, 1.79952),  # 1
        (26.111, 8.17, None),
        (569.99, 1.9, 1.7725),
        (121.96, 0.1, None),
        (35.687, 4.73, 1.80518),  # 5
        (68.451, 0.2, 1.58921),
        (68.451, d7, None),
        (34.351, 3.87, 1.7725),
        (-405.893, 2.7, None),
        (26.06, 3.47, 1.7725),  # 10
        (120.217, 0.91, None),
        (-142.298, 7.0, 1.80518),
        (18.32, 4.78, None),
        (136.211, 2.84, 1.58144),
        (-34.654, d15, None),  # 15
        (207.252, 1.92, 1.6727),
        (-224.694, 0.0, None),
        (-224.694, 1.5, 1.6968),
        (95.103, d19, None),  # 19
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

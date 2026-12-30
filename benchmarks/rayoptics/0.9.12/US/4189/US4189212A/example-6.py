"""Zoom lens, 13 elements, 25 to 47.766 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d23
    1: (35.02, 38.879299),
    2: (15.341, 47.492031),
    3: (0.861, 59.625126),
}


def rows(d9, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (74.96, 3.7, 1.76684),  # 1
        (31.585, 9.3, None),
        (-1100.0, 4.8, 1.50137),
        (-67.23, 0.1, None),
        (-190.332, 2.1, 1.80985),  # 5
        (-89.0, 1.0, 1.76684),
        (36.661, 18.5, None),
        (56.6, 3.5, 1.74),
        (113.765, d9, None),
        (56.0, 3.5, 1.53172),  # 10
        (-121.0, 1.5, 1.80518),
        (-275.395, 0.1, None),
        (31.2, 3.9, 1.50137),
        (220.0, 0.1, None),
        (21.365, 6.7, 1.50137),  # 15
        (79.163, 3.75, None),
        (-554.0, 2.4, 1.80518),
        (16.7, 1.9, None),
        (350.0, 1.1, 1.6968),
        (87.133, 2.5, 1.50137),  # 20
        (-54.953, 0.1, None),
        (167.188, 2.1, 1.59551),
        (-62.039, d23, None),  # 23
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

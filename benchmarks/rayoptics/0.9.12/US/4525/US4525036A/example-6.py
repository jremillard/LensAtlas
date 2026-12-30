"""Zoom lens, 14 elements, 1 to 3.797 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.13, 1.627, 0.213, 0.428592),
    2: (1.095, 0.47, 0.086, 0.844352),
    3: (1.59, 0.165, 0.216, 0.426052),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (5.115, 0.15, 1.80518),  # 1
        (2.568, 0.61, 1.58913),
        (-6.924, 0.01, None),
        (2.083, 0.25, 1.58913),
        (3.418, d5, None),  # 5
        (88.383, 0.08, 1.7725),
        (1.405, 0.22, None),
        (-1.621, 0.08, 1.7725),
        (1.3, 0.23, 1.84666),
        (-46.805, d10, None),  # 10
        (-2.534, 0.08, 1.6968),
        (3687.097, d12, None),
        (0.0, 0.1, None),
        (8.084, 0.27, 1.6968),
        (-1.935, 0.07, None),  # 15
        (2.173, 0.25, 1.6968),
        (-7.824, 0.1, None),
        (-2.042, 0.09, 1.84666),
        (-19.819, 0.01, None),
        (1.622, 0.34, 1.60311),  # 20
        (-4.974, 0.72, None),
        (-3.555, 0.08, 1.834),
        (0.897, 0.2, None),
        (5.416, 0.22, 1.51633),
        (-1.726, 0.01, None),  # 25
        (1.167, 0.41, 1.51633),
        (-2.565, 0.08, None),
        (0.0, 0.47, 1.51633),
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

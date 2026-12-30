"""Zoom lens, 14 elements, 5.97 to 56.3 mm, f/1.2 to 1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d11, d13, d31
    1: (0.8, 16.84, 7.42, 5.117858),
    2: (19.39, 4.87, 0.8, 5.113864),
}


def rows(d5, d11, d13, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (54.276, 1.5, 1.80518),  # 1
        (25.791, 9.7, 1.60311),
        (0.0, 0.1, None),
        (26.671, 5.0, 1.7725),
        (95.465, d5, None),  # 5
        (47.529, 1.2, 1.804),
        (7.254, 4.3, None),
        (-17.826, 1.2, 1.7725),
        (26.926, 0.1, None),
        (17.025, 2.2, 1.84666),  # 10
        (-91.044, d11, None),
        (-19.197, 1.2, 1.6968),
        (0.0, d13, None),
        (0.0, 0.5, 1.51633),
        (0.0, 3.8, None),  # 15
        (27.652, 5.8, 1.65844),
        (-24.904, 0.1, None),
        (20.248, 4.0, 1.51633),
        (-99.164, 1.75, None),
        (-18.242, 1.2, 1.84666),  # 20
        (0.0, 0.1, None),
        (12.195, 5.1, 1.51633),
        (-97.894, 2.57, None),
        (40.709, 1.2, 1.7859),
        (7.554, 1.4, None),  # 25
        (15.613, 2.2, 1.48749),
        (-104.358, 0.1, None),
        (10.405, 2.8, 1.48749),
        (0.0, 1.0, None),
        (0.0, 4.7, 1.49782),  # 30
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
print(json.dumps(out))

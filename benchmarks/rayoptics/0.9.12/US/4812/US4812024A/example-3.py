"""Zoom lens, 14 elements, 1 to 5.6 mm, f/1.4 to 1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.1256, 2.2294, 0.2141, 0.785931),
    2: (2.154, 0.2614, 0.1537, 0.787948),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (7.793, 0.134, 1.80518),  # 1
        (3.503, 0.569, 1.51633),
        (-10.463, 0.016, None),
        (2.804, 0.397, 1.60311),
        (12.784, d5, None),  # 5
        (10.092, 0.086, 1.713),
        (1.247, 0.299, None),
        (-1.632, 0.086, 1.713),
        (1.72, 0.268, 1.80518),
        (-204.843, d10, None),  # 10
        (-2.609, 0.096, 1.713),
        (-33.052, d12, None),
        (22.168, 0.387, 1.713),
        (-2.037, 0.107, None),
        (0.0, 0.215, None),  # 15
        (4.745, 0.268, 1.65844),
        (-8.724, 0.19, None),
        (-2.084, 0.107, 1.80518),
        (-5.021, 0.016, None),
        (3.134, 0.268, 1.63854),  # 20
        (-48.809, 1.397, None),
        (5.383, 0.086, 1.80518),
        (1.798, 0.115, None),
        (4.523, 0.311, 1.51633),
        (-2.536, 0.016, None),  # 25
        (2.917, 0.279, 1.51633),
        (-6.661, 0.43, None),
        (0.0, 0.591, 1.51633),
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))

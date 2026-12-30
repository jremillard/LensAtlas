"""Zoom lens, 9 elements, 14.8 to 7.65 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.38  # no value depends on it

POSITIONS = {  # d4, d9, d10, d18, d20
    1: (8.218, 1.5, 1.5, 2.0, 1.860287),
    2: (4.501, 5.217, 1.804, 1.696, 1.86035),
    3: (0.8, 8.918, 2.253, 1.247, 1.860264),
}


def rows(d4, d9, d10, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (25.107, 1.2, 1.84666),  # 1
        (15.861, 1.1, None),
        (18.975, 4.8, 1.7725),
        (-101.514, d4, None),
        (21.211, 0.9, 1.781),  # 5
        (8.919, 2.4, None),
        (-13.384, 0.9, 1.72),
        (15.208, 2.0, 1.84666),
        (-190.19, d9, None),
        (0.0, d10, None),  # 10
        (8.334, 2.9, 1.7725),
        (-33.264, 1.9, None),
        (-8.91, 1.9, 1.84666),
        (10.559, 1.0, None),
        (70.057, 3.3, 1.7425),  # 15
        (-9.925, 0.1, None),
        (12.062, 3.8, 1.7425),
        (-91.78, d18, None),
        (0.0, 8.0, 1.5168),
        (0.0, d20, None),  # 20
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

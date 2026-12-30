"""Zoom lens, 10 elements, 1 to 2.71 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d20
    1: (1.5647, 1.595043),
    2: (0.6893, 2.135539),
    3: (0.1193, 3.087667),
}


def rows(d10, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (2.2537, 0.0694, 1.816),  # 1
        (1.1609, 0.1666, None),
        (2.7666, 0.2082, 1.72916),
        (-3.861, 0.0035, None),
        (-7.2312, 0.59, 1.83481),  # 5
        (0.8623, 0.2513, None),
        (-3.6135, 0.0521, 1.6968),
        (16.138, 0.0153, None),
        (1.468, 0.1406, 1.80518),
        (18.7409, d10, None),  # 10
        (1.7249, 0.118, 1.6968),
        (-29.2377, 0.0069, None),
        (1.0075, 0.1232, 1.50048),
        (2.7792, 0.0035, None),
        (0.7513, 0.118, 1.48749),  # 15
        (1.3197, 0.1045, None),
        (6.2101, 0.1683, 1.84666),
        (0.633, 0.0861, None),
        (2.2208, 0.1163, 1.62588),
        (-1.6372, d20, None),  # 20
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

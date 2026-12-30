"""Zoom lens, 9 elements, 28.8 to 80.64 mm, f/3.54 to 6.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16, d20
    1: (19.8167, 8.5385, 13.974905),
    2: (9.6351, 5.8152, 26.704752),
    3: (1.28, 3.745, 52.096734),
}


def rows(d4, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-200.6368, 1.408, 1.84042),  # 1
        (19.0264, 3.7715, None),
        (23.3592, 3.84, 1.86074),
        (45.39, d4, None),
        (26.3701, 3.3959, 1.48749),  # 5
        (-38.9879, 0.896, None),
        (0.0, 1.92, None),
        (17.3509, 2.2934, 1.6968),
        (237.2862, 0.6771, None),
        (-51.0642, 1.28, 1.80384),  # 10
        (15.584, 1.154, None),
        (17.7135, 3.0091, 1.56384),
        (-40.4775, 0.64, None),
        (0.0, 3.7024, None),
        (139.6357, 1.28, 1.79668),  # 15
        (29.8436, d16, None),
        (160.1058, 4.7692, 1.64831),
        (-21.5588, 2.9224, None),
        (-12.9247, 1.28, 1.7481),
        (-55.8002, d20, None),  # 20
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

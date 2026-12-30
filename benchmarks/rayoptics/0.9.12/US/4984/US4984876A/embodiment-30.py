"""Zoom lens, 9 elements, 22 to 9.2 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d20
    1: (12.873, 1.8, 2.089335),
    2: (6.965, 9.579, 2.089738),
    3: (1.0, 12.864, 2.089751),
}


def rows(d4, d9, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (31.58, 1.4, 1.84666),  # 1
        (17.516, 1.35, None),
        (19.812, 6.0, 1.7725),
        (-95.136, d4, None),
        (30.621, 1.0, 1.7725),  # 5
        (11.301, 2.3, None),
        (-15.719, 1.0, 1.713),
        (13.92, 2.5, 1.80518),
        (-192.32, d9, None),
        (0.0, 1.5, None),  # 10
        (9.797, 3.2, 1.7725),
        (-55.688, 2.2, None),
        (-12.39, 2.2, 1.84666),
        (11.506, 1.1, None),
        (67.549, 3.1, 1.7425),  # 15
        (-12.763, 0.1, None),
        (13.089, 3.5, 1.7425),
        (-210.947, 3.0, None),
        (0.0, 8.5, 1.5168),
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

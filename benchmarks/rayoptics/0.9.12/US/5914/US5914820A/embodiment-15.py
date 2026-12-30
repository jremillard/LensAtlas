"""Zoom lens, 10 elements, 82.5 to 55 mm, f/3.02 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d21
    1: (2.0, 27.781, 9.859462),
    2: (17.471, 11.375, 9.858075),
    3: (30.732, 2.0, 9.857413),
}


def rows(d4, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (676.585, 4.0, 1.618),  # 1
        (45.769, 11.163, None),
        (44.004, 4.0, 1.84666),
        (50.24, d4, None),
        (62.527, 5.0, 1.618),  # 5
        (754.256, 0.5, None),
        (82.261, 3.0, 1.80518),
        (41.588, 2.0, None),
        (54.541, 7.0, 1.618),
        (-137.617, d10, None),  # 10
        (33.19, 8.0, 1.84666),
        (32.84, 14.0, None),
        (-103.203, 4.0, 1.6815),
        (45.848, 10.0, None),
        (5254.861, 4.0, 1.80518),  # 15
        (93.889, 12.0, 1.6968),
        (-63.501, 0.5, None),
        (68.713, 16.0, 1.618),
        (-170.704, 5.0, None),
        (0.0, 40.0, 1.5168),  # 20
        (0.0, d21, None),  # 21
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

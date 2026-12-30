"""Zoom lens, 6 elements, 210 to 185 mm, f/6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8, d11, d13
    1: (1.8, 3.3, 6.7, 2.94, 184.756533),
    2: (17.73, 3.65, 6.35, 12.92, 155.307384),
    3: (15.5, 3.5, 6.5, 15.0, 151.820576),
}


def rows(d2, d6, d8, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-147.26, 3.79, 1.5168),  # 1
        (-1684.49, d2, None),
        (53.49, 6.5, 1.713),
        (145.04, 0.5, None),
        (97.0, 5.0, 1.6204),  # 5
        (160.84, d6, None),
        (-194.71, 4.25, 1.5927),
        (44.91, d8, None),
        (0.0, 0.0, None),
        (84.84, 6.5, 1.7725),  # 10
        (-134.57, d11, None),
        (153.06, 3.59, 1.5182),
        (79.88, d13, None),  # 13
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

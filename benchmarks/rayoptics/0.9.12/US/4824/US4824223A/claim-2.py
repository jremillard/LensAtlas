"""Zoom projection lens, 70 to 120 mm F/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d14
    1: (51.0, 0.7, 57.8559),
    2: (2.139, 49.561, 54.1352),
}


def rows(d2, d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-141.25, 2.0, 1.487),  # 1
        (262.27, d2, None),
        (53.858, 3.5, 1.713),
        (205.35, 7.0, None),
        (57.876, 9.6, 1.805),  # 5
        (32.313, 1.105, None),
        (45.643, 3.2, 1.713),
        (117.15, d8, None),
        (22.582, 7.6, 1.744),
        (34.227, 1.837, None),  # 10
        (-658.79, 1.2, 1.773),
        (26.799, 6.4, None),
        (81.752, 3.5, 1.744),
        (-81.752, d14, None),  # 14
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

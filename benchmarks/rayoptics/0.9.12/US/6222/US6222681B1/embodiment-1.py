"""Zoom lens, 9 elements, 4.8 to 13 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d19
    1: (1.502, 9.344, 4.506, 1.0, 6.826299),
    2: (5.956, 4.89, 2.27, 3.236, 6.826827),
    3: (8.159, 2.687, 0.83, 4.676, 6.826816),
}


def rows(d6, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (38.719, 0.993, 1.81263),  # 1
        (18.599, 1.85, None),
        (42.012, 3.299, 1.62555),
        (-66.36, 0.2, None),
        (15.036, 2.89, 1.77621),  # 5
        (50.573, d6, None),
        (53.294, 0.719, 1.8393),
        (4.66, 2.358, None),
        (-11.89, 0.733, 1.69975),
        (8.97, 2.499, 1.85505),  # 10
        (-128.575, d11, None),
        (0.0, 1.68, None),
        (22.613, 2.124, 1.74794),
        (-21.664, d14, None),
        (12.175, 1.112, 1.85505),  # 15
        (5.03, 3.651, 1.62555),
        (-18.086, d17, None),
        (0.0, 4.21, 1.51872),
        (0.0, d19, None),  # 19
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

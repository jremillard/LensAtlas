"""Zoom lens, 8 elements, 68.2 to 36 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (1.6, 65.155681),
    2: (38.37, 44.840045),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (344.26, 3.6, 1.7495),  # 1
        (-194.18, 0.1, None),
        (-1688.9, 2.0, 1.7495),
        (25.85, 11.04, None),
        (30.41, 3.0, 1.8052),  # 5
        (39.77, d6, None),
        (41.7, 2.6, 1.6214),
        (112.3, 0.1, None),
        (33.86, 3.5, 1.6214),
        (139.33, 0.1, None),  # 10
        (26.46, 3.5, 1.6214),
        (84.2, 4.63, None),
        (-141.36, 2.2, 1.8052),
        (19.63, 4.0, None),
        (102.37, 3.0, 1.683),  # 15
        (-38.27, d16, None),  # 16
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

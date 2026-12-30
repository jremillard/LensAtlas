"""Zoom lens, 9 elements, 14.8 to 7.65 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.38  # no value depends on it

POSITIONS = {  # d4, d9, d20
    1: (9.818, 1.5, 0.647867),
    2: (5.954, 5.0, 0.647848),
    3: (1.0, 7.32, 0.647757),
}


def rows(d4, d9, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (24.331, 1.2, 1.84666),  # 1
        (16.131, 1.1, None),
        (19.104, 5.7, 1.7725),
        (-119.429, d4, None),
        (24.423, 0.9, 1.781),  # 5
        (8.241, 2.4, None),
        (-11.348, 0.9, 1.717),
        (16.762, 2.3, 1.8466),
        (-38.695, d9, None),
        (0.0, 1.5, None),  # 10
        (9.009, 2.8, 1.7725),
        (-22.169, 1.9, None),
        (-8.124, 1.9, 1.84666),
        (12.121, 1.0, None),
        (-797.728, 3.3, 1.7425),  # 15
        (-9.076, 0.1, None),
        (12.014, 4.4, 1.7425),
        (-67.356, 2.0, None),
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

"""Zoom lens of a copying machine, 185 to 209.2 mm, 0.5 to 2 times, 5 lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11
    1: (21.12, 6.37, 5.86, 260.34),
    2: (5.89, 5.49, 2.64, 327.01),
    3: (1.0, 5.2, 1.6, 398.19),
    4: (2.52, 5.09, 6.26, 463.61),
    5: (7.36, 4.76, 21.11, 512.61),
}


def rows(d2, d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-172.29, 3.8, 1.5168),  # 1
        (0.0, d2, None),
        (47.4, 8.3, 1.691),
        (223.75, d4, None),
        (-135.51, 3.7, 1.6259),  # 5
        (44.08, 5.0, None),
        (0.0, 0.5, None),
        (83.42, 4.9, 1.7725),
        (-102.52, d9, None),
        (200.23, 3.6, 1.5168),  # 10
        (88.47, d11, None),  # 11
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))

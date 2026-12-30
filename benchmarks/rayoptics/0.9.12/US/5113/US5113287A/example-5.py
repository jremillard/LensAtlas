"""Zoom lens, 9 elements, 39.11 to 83 mm, f/3.2 to 6.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d18
    1: (12.78, 7.492338),
    2: (6.59, 24.35473),
    3: (2.22, 49.63423),
}


def rows(d10, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (20.88, 2.16, 1.68893),  # 1
        (52.26, 1.92, None),
        (-19.53, 5.0, 1.834),
        (19.53, 3.1, 1.51633),
        (-38.66, 0.35, None),  # 5
        (82.89, 2.67, 1.58913),
        (-23.9, 0.15, None),
        (195.42, 2.3, 1.58913),
        (-32.86, 1.2, None),
        (0.0, d10, None),  # 10
        (-58.33, 3.0, 1.62004),
        (-20.71, 3.16, None),
        (-17.92, 1.1, 1.6968),
        (-191.67, 1.65, None),
        (-32.64, 1.5, 1.60311),  # 15
        (-47.65, 1.93, None),
        (-23.01, 1.3, 1.6968),
        (-52.15, d18, None),  # 18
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

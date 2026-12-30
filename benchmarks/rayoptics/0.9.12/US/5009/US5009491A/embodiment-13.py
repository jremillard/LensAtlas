"""Zoom lens, 10 elements, 10.3 to 29.4 mm, f/1.23 to 2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.52  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (32.398, 1.5, 0.08280895),
    2: (16.003, 9.246, 0.08285968),
    3: (2.5, 27.457, 0.0826245),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-78.668, 1.3, 1.713),  # 1
        (16.478, 3.0, 1.80518),
        (32.653, d3, None),
        (244.395, 1.1, 1.80518),
        (21.277, 3.8, 1.713),  # 5
        (-71.815, 0.1, None),
        (33.45, 3.0, 1.713),
        (-73.387, d8, None),
        (0.0, 1.5, None),
        (11.799, 4.0, 1.805),  # 10
        (18.578, 3.0, None),
        (-115.597, 1.7, 1.7569),
        (9.136, 2.6, None),
        (-81.329, 1.9, 1.713),
        (-17.643, 0.1, None),  # 15
        (21.429, 2.4, 1.713),
        (-38.193, 2.0, None),
        (0.0, 8.5, 1.45851),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

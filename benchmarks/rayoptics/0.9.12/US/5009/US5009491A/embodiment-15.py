"""Zoom lens, 10 elements, 10.25 to 29.3 mm, f/1.03 to 1.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (34.205, 1.5, 0.3107458),
    2: (16.57, 9.173, 0.3106642),
    3: (2.3, 26.92, 0.3109574),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-72.482, 1.3, 1.713),  # 1
        (16.968, 3.1, 1.80518),
        (35.17, d3, None),
        (208.232, 1.1, 1.80518),
        (21.763, 4.9, 1.713),  # 5
        (-67.815, 0.1, None),
        (35.079, 3.6, 1.713),
        (-81.379, d8, None),
        (0.0, 1.5, None),
        (12.035, 5.1, 1.805),  # 10
        (16.931, 2.6, None),
        (-100.925, 1.6, 1.7569),
        (9.117, 2.5, None),
        (-73.924, 1.9, 1.713),
        (-17.538, 0.1, None),  # 15
        (22.464, 2.6, 1.713),
        (-28.083, 1.5, None),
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

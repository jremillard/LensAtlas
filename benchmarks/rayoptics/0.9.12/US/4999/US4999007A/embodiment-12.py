"""Zoom lens, 5 elements, 9 to 18 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d4, d5, d7, d11
    1: (30.698, 0.8, 6.415, 0.8, 14.803251),
    2: (13.683, 8.499, 4.602, 1.248, 16.168282),
    3: (2.576, 14.346, 2.522, 2.246, 17.24966),
}


def rows(d2, d4, d5, d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (44.6155, 1.0, 1.6968),  # 1
        (13.8602, d2, None),
        (29.1628, 1.8046, 1.7495),
        (-269.295, d4, None),
        (0.0, d5, None),  # 5
        (19.4465, 1.937, 1.7725),
        (-21.8407, d7, None),
        (-10.0631, 1.0, 1.7847),
        (19.8031, 0.9077, None),
        (94.3387, 2.1278, 1.7859),  # 10
        (-10.1085, d11, None),  # 11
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

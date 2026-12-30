"""Zoom lens, 6 elements, 10.25 to 19.6 mm, f/2.86 to 3.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (17.851, 0.01, 12.48383),
    2: (9.344, 2.753, 12.48327),
    3: (2.7, 6.849, 12.48277),
}


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (52.347, 1.4, 1.713),  # 1
        (9.495, 2.1, None),
        (9.67, 2.6, 1.80518),
        (10.806, d4, None),
        (0.0, 1.0, None),  # 5
        (11.244, 2.9, 1.781),
        (-28.42, 1.6, None),
        (-10.653, 2.7, 1.7552),
        (9.541, 1.0, None),
        (18.038, 3.6, 1.7725),  # 10
        (-10.627, d11, None),
        (0.0, 7.6, 1.5168),
        (0.0, d13, None),  # 13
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

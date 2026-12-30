"""Zoom lens, 7 elements, 142.79 to 196 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d15
    1: (40.0, 3.0, 150.34944),
    2: (18.53, 11.89, 150.350248),
    3: (0.21, 22.3, 150.355508),
}


def rows(d4, d10, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-335.45, 3.0, 1.75582),  # 1
        (90.985, 9.07, None),
        (103.395, 6.97, 1.805),
        (228.134, d4, None),
        (88.869, 12.0, 1.805),  # 5
        (662.978, 13.26, None),
        (91.45, 2.64, 1.805),
        (33.386, 0.2, None),
        (33.513, 12.0, 1.62372),
        (-690.075, d10, None),  # 10
        (0.0, 13.28, None),
        (-57.373, 1.8, 1.49116),
        (136.409, 3.25, None),
        (-130.991, 12.0, 1.805),
        (-55.681, d15, None),  # 15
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

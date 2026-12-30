"""Zoom lens, 8 elements, 20.6 to 38.6 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (31.21, 23.212218),
    2: (14.1, 27.330452),
    3: (1.02, 33.229454),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (40.7, 1.6, 1.83481),  # 1
        (23.588, 9.12, None),
        (-54.49, 1.36, 1.618),
        (485.0, 0.1, None),
        (60.078, 2.43, 1.80518),  # 5
        (126.23, d6, None),
        (75.21, 3.06, 1.804),
        (-123.305, 0.1, None),
        (19.175, 4.26, 1.72916),
        (50.501, 0.1, None),  # 10
        (22.534, 2.53, 1.618),
        (37.05, 2.08, None),
        (-115.546, 2.94, 1.80518),
        (15.718, 4.44, None),
        (89.373, 2.22, 1.83481),  # 15
        (-29.702, d16, None),  # 16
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

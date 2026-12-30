"""Zoom lens, 7 elements, 61.55 to 175.17 mm, f/4.3 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d11, d13
    1: (25.38, 65.47, 10.67, 11.358708),
    2: (50.92, 30.56, 20.03, 11.364395),
    3: (76.47, 1.62, 23.42, 11.365723),
}


def rows(d3, d6, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (112.526, 5.98, 1.51633),  # 1
        (-78.491, 1.9, 1.60342),
        (-348.351, d3, None),
        (-89.765, 1.2, 1.72342),
        (23.994, 4.43, 1.84666),  # 5
        (60.816, d6, None),
        (54.304, 4.05, 1.72342),
        (-214.784, 3.48, None),
        (28.962, 2.0, 1.84666),
        (17.74, 5.69, 1.48749),  # 10
        (48.67, d11, None),
        (0.0, 80.0, 1.56833),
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

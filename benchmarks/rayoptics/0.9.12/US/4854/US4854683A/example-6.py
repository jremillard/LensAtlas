"""Zoom lens, 7 elements, 39.1 to 67.9 mm, f/3.6 to 6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d14
    1: (10.904, 1.949, 9.723062),
    2: (5.091, 18.038, 9.711449),
    3: (0.678, 39.23, 9.687687),
}


def rows(d8, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (12.383, 2.6, 1.8061),  # 1
        (63.955, 0.62, None),
        (-59.202, 0.8, 1.71736),
        (11.532, 3.35, None),
        (-28.176, 2.0, 1.497),  # 5
        (-22.943, 0.15, None),
        (25.971, 2.65, 1.497),
        (-20.95, d8, None),
        (-28.283, 3.1, 1.53172),
        (-14.514, 2.81, None),  # 10
        (-12.657, 1.45, 1.62041),
        (-1442.38, d12, None),
        (-738.79, 4.5, 1.6968),
        (-60.904, d14, None),  # 14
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

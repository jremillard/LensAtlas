"""Zoom lens, 7 elements, 100 to 150 mm, f/5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d14
    1: (5.05, 4.31, 54.764918),
    2: (14.62, 38.16, 20.946457),
}


def rows(d6, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (43.31, 6.88, 1.713),  # 1
        (2581.29, 16.82, None),
        (-41.51, 0.95, 1.68893),
        (70.08, 0.28, None),
        (113.59, 2.4, 1.744),  # 5
        (-50.05, d6, None),
        (56.72, 1.34, 1.76182),
        (25.75, 4.89, None),
        (-50.15, 3.77, 1.84666),
        (-51.57, d10, None),  # 10
        (-25.6, 3.816, 1.713),
        (-32.41, 11.297, None),
        (235.78, 11.25, 1.834),
        (-65.41, d14, None),  # 14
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
print(json.dumps(out))

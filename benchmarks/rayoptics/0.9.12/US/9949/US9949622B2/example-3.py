"""Endoscope objective, 9 elements, 0.72 mm, f/3.58 to 3.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.036  # no value depends on it

POSITIONS = {  # d7, d9
    1: (0.26, 1.08),
    2: (0.79, 0.55),
}


def rows(d7, d9):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.41, 1.883),  # 1
        (1.187, 0.52, None),
        (0.0, 0.6, 1.518),
        (0.0, 0.13, None),
        (-10.716, 0.42, 1.883),  # 5
        (1.435, 0.79, 1.84666),
        (-25.907, d7, None),
        (1.28, 0.52, 1.48749),
        (1.504, d9, None),
        (-6.016, 0.91, 1.64769),  # 10
        (-0.915, 0.31, 1.883),
        (-3.148, 0.06, None),
        (0.0, 0.0, None),
        (43.657, 1.0, 1.48749),
        (-2.302, 0.03, None),  # 15
        (3.834, 0.91, 1.48749),
        (-1.454, 0.31, 1.92286),
        (-2.191, 3.22, None),  # 18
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

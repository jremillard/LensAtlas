"""Zoom lens, 12 elements, 51.24 to 194 mm, f/4.48 to 6.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (0.1, 23.7, 38.641236),
    2: (32.4, 7.9, 51.421919),
    3: (37.4, 0.9, 63.271756),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (98.49, 1.0, 1.834),  # 1
        (47.31, 4.4, 1.497),
        (688.58, 0.1, None),
        (67.55, 4.3, 1.4875),
        (-180.79, d5, None),  # 5
        (-2143.83, 1.0, 1.651),
        (52.85, 2.6, None),
        (-32.61, 1.0, 1.6204),
        (20.23, 2.9, 1.7552),
        (60.22, d10, None),  # 10
        (0.0, 1.5, None),
        (90.67, 2.8, 1.4875),
        (-52.05, 0.1, None),
        (23.77, 4.8, 1.5163),
        (-40.47, 1.0, 1.7552),  # 15
        (873.28, 27.0, None),
        (45.8, 1.0, 1.651),
        (20.63, 2.9, 1.5814),
        (-116.29, 1.3, None),
        (-20.08, 1.5, 1.744),  # 20
        (-61.4, d21, None),  # 21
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

"""Projection zoom lens, 17 elements, 1 to 1.3 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.05  # no value depends on it

POSITIONS = {  # d14, d19, d21, d22, d31, d35
    1: (0.686, 2.03, 0.106, 0.921, 0.053, -0.01113457),
    2: (0.468, 1.23, 0.798, 0.77, 0.53, -0.01635357),
    3: (0.404, 0.837, 1.091, 0.701, 0.764, -0.01930158),
}


def rows(d14, d19, d21, d22, d31, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (5.17, 0.37, 1.7725),  # 1
        (115.079, 0.009, None),
        (3.892, 0.107, 1.497),
        (1.882, 0.362, None),
        (7.0, 0.09, 1.497),  # 5
        (2.18, 0.487, None),
        (-2.886, 0.079, 1.8081),
        (-34.641, 0.265, None),
        (7.148, 0.289, 1.533),
        (-3.026, 0.009, None),  # 10
        (17.56, 0.071, 1.497),
        (2.04, 0.231, None),
        (-5.901, 0.075, 1.497),
        (2.79, d14, None),
        (-2.991, 0.064, 1.8449),  # 15
        (2.215, 0.318, 1.6158),
        (-2.271, 0.327, None),
        (3.039, 0.219, 1.6119),
        (-7.388, d19, None),
        (3.514, 0.17, 1.4388),  # 20
        (-13.731, d21, None),
        (0.0, d22, None),
        (2.467, 0.056, 1.58),
        (1.64, 0.347, None),
        (-1.096, 0.062, 1.8165),  # 25
        (8.67, 0.283, 1.497),
        (-1.505, 0.007, None),
        (-23.916, 0.252, 1.497),
        (-1.962, 0.006, None),
        (15.36, 0.302, 1.4388),  # 30
        (-1.997, d31, None),
        (3.518, 0.234, 1.497),
        (-14.076, 1.552, None),
        (0.0, 1.861, 1.5163),
        (0.0, d35, None),  # 35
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

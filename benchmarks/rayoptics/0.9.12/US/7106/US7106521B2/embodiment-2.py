"""Zoom lens, 9 elements, 6.23 to 11.84 mm, f/3.91 to 3.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.31  # no value depends on it

POSITIONS = {  # d3, d8, d14, d16, d18
    1: (0.49, 6.89, 2.0, 5.84, 0.700568),
    2: (3.33, 4.04, 1.58, 6.26, 0.701458),
    3: (6.17, 1.2, 1.26, 6.58, 0.700326),
}


def rows(d3, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (16.316, 0.7, 1.84666),  # 1
        (11.335, 2.77, 1.804),
        (74.097, d3, None),
        (23.053, 0.5, 1.834),
        (4.849, 2.16, None),  # 5
        (-11.431, 0.5, 1.48749),
        (6.428, 1.88, 1.84666),
        (114.773, d8, None),
        (0.0, 0.7, None),
        (4.99, 1.91, 1.70154),  # 10
        (-3.997, 1.87, 1.84666),
        (5.633, 0.2, None),
        (18.477, 1.01, 1.84666),
        (-16.287, d14, None),
        (25.923, 1.26, 1.883),  # 15
        (-15.415, d16, None),
        (0.0, 2.21, 1.5168),
        (0.0, d18, None),  # 18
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

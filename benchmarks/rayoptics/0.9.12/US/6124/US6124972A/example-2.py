"""Zoom lens, 15 elements, 76.53 to 291.99 mm, f/4.05 to 5.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d23, d26
    1: (4.0, 26.33, 4.0, 35.64, 20.82, 39.616994),
    2: (28.75, 18.1, 12.23, 28.12, 16.71, 51.26207),
    3: (59.0, 2.56, 27.77, 27.11, 3.47, 65.461104),
}


def rows(d5, d10, d16, d18, d23, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (117.46, 2.8, 1.80518),  # 1
        (70.46, 6.1, 1.51633),
        (896.98, 0.2, None),
        (110.38, 5.4, 1.48749),
        (-444.29, d5, None),  # 5
        (-103.08, 1.5, 1.7725),
        (79.32, 2.8, None),
        (-70.54, 1.5, 1.60311),
        (43.52, 3.6, 1.84666),
        (188.82, d10, None),  # 10
        (70.72, 4.1, 1.60311),
        (-95.89, 0.2, None),
        (69.47, 4.6, 1.60311),
        (-58.59, 1.5, 1.834),
        (275.47, 2.0, None),  # 15
        (0.0, d16, None),
        (-56.86, 2.5, 1.51633),
        (-84.28, d18, None),
        (137.95, 5.4, 1.60311),
        (-33.51, 1.5, 1.76182),  # 20
        (-91.67, 0.2, None),
        (66.61, 3.3, 1.60311),
        (-2072.51, d23, None),
        (-67.27, 1.5, 1.7725),
        (29.73, 4.0, 1.80518),  # 25
        (92.37, d26, None),  # 26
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

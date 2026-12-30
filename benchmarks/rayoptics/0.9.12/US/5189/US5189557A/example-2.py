"""Zoom lens, 18 elements, 36 to 342.02 mm, f/3.4 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20, d23, d30, d33
    1: (1.57, 36.32, 3.19, 19.72, 13.92, 44.80934),
    2: (47.42, 14.04, 15.48, 7.43, 18.89, 62.13077),
    3: (71.57, 3.32, 20.94, 1.98, 1.83, 89.92955),
}


def rows(d6, d14, d20, d23, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (152.525, 3.0, 1.834),  # 1
        (76.259, 0.9, None),
        (76.442, 9.0, 1.497),
        (-460.709, 0.2, None),
        (73.385, 6.8, 1.497),  # 5
        (622.761, d6, None),
        (12695.598, 1.9, 1.83481),
        (31.222, 6.4, None),
        (-86.957, 1.5, 1.804),
        (87.564, 1.0, None),  # 10
        (51.367, 5.5, 1.84666),
        (-51.361, 0.8, None),
        (-49.759, 1.5, 1.804),
        (78.545, d14, None),
        (0.0, 1.0, None),  # 15
        (79.724, 3.3, 1.60311),
        (-78.464, 0.2, None),
        (34.542, 5.2, 1.48749),
        (-65.248, 1.5, 1.84666),
        (207.267, d20, None),  # 20
        (-47.264, 1.5, 1.70154),
        (35.623, 3.8, 1.84666),
        (321.252, d23, None),
        (-92.593, 3.6, 1.5725),
        (-34.689, 0.2, None),  # 25
        (167.116, 3.5, 1.56384),
        (-82.404, 0.2, None),
        (43.708, 7.0, 1.497),
        (-33.91, 1.8, 1.834),
        (925.578, d30, None),  # 30
        (116.459, 3.2, 1.72825),
        (-97.569, 1.5, 1.804),
        (45.298, d33, None),  # 33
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

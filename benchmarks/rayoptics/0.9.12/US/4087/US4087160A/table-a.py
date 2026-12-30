"""Zoom lens, 16 elements, 0.46 to 3.44 mm, f/1.2 to 1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.023  # no value depends on it

POSITIONS = {  # d7, d12, d14, d30
    1: (0.061, 1.54, 0.416, 0.7141325),
    2: (0.951, 0.575, 0.49, 0.7139622),
    3: (1.773, 0.184, 0.059, 0.7072803),
}


def rows(d7, d12, d14, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (21.871, 0.15, 1.805),  # 1
        (3.172, 0.46, 1.607),
        (-262.556, 0.01, None),
        (3.74, 0.32, 1.689),
        (30.344, 0.01, None),  # 5
        (3.047, 0.29, 1.744),
        (8.896, d7, None),
        (5.897, 0.08, 1.691),
        (1.02, 0.39, None),
        (-1.317, 0.15, 1.847),  # 10
        (-0.954, 0.06, 1.569),
        (6.8, d12, None),
        (-1.018, 0.06, 1.744),
        (-3.854, d14, None),
        (5.601, 0.17, 1.62),  # 15
        (-2.361, 0.01, None),
        (3.879, 0.14, 1.62),
        (-5.87, 0.06, None),
        (0.0, 0.32, 1.517),
        (0.0, 0.21, None),  # 20
        (1.752, 0.18, 1.62),
        (-6.856, 0.01, None),
        (1.015, 0.18, 1.62),
        (2.066, 0.25, None),
        (-1.059, 0.14, 1.847),  # 25
        (1.059, 0.21, None),
        (0.0, 0.21, 1.713),
        (-0.772, 0.01, None),
        (0.953, 0.14, 1.62),
        (4.297, d30, None),  # 30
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

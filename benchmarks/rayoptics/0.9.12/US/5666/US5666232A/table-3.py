"""Zoom lens, 8 elements, 142.1 to 195.04 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d17
    1: (41.31, 3.0, 158.101507),
    2: (19.45, 8.14, 158.094233),
    3: (0.78, 14.16, 158.108761),
}


def rows(d6, d12, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (82.501, 1.8, 1.49),  # 1
        (56.408, 20.03, None),
        (-143.662, 1.8, 1.73421),
        (745.351, 0.2, None),
        (195.997, 4.95, 1.805),  # 5
        (477.592, d6, None),
        (101.692, 8.23, 1.75398),
        (-510.424, 16.08, None),
        (109.274, 6.74, 1.7434),
        (-96.595, 0.2, None),  # 10
        (-91.329, 4.7, 1.805),
        (-439.381, d12, None),
        (0.0, 3.0, None),
        (-64.342, 1.8, 1.70618),
        (109.036, 5.53, None),  # 15
        (-112.221, 5.33, 1.805),
        (-48.005, d17, None),  # 17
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

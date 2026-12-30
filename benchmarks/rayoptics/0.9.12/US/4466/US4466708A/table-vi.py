"""Zoom lens, 11 elements, 72 to 196.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19
    1: (1.5, 45.48, 37.643),
    2: (22.74, 23.14, 37.02317),
    3: (30.29, 1.5, 36.27171),
}


def rows(d5, d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (96.76, 6.5, 1.517),  # 1
        (-187.65, 0.2, None),
        (93.47, 8.1, 1.517),
        (-116.67, 3.5, 1.755),
        (589.22, d5, None),  # 5
        (557.43, 2.0, 1.691),
        (41.2, 4.0, None),
        (-49.37, 2.0, 1.64),
        (25.9, 5.35, 1.679),
        (522.41, d10, None),  # 10
        (52.43, 3.7, 1.565),
        (-126.28, 0.2, None),
        (32.66, 6.8, 1.517),
        (-71.33, 2.73, 1.785),
        (99.3, 43.53, None),  # 15
        (-18.06, 2.0, 1.744),
        (-38.92, 0.2, None),
        (151.19, 3.4, 1.663),
        (-66.42, d19, None),  # 19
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

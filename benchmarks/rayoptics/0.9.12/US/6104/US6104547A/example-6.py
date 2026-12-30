"""Zoom lens, 12 elements, 1 to 3 mm, f/2.5 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d23, d25
    1: (0.19, 2.75, 0.72, 0.19, 0.825702),
    2: (1.24, 1.7, 0.55, 0.36, 0.82251),
    3: (2.39, 0.55, 0.37, 0.54, 0.822671),
}


def rows(d5, d11, d14, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (9.421, 0.25, 1.84666),  # 1
        (5.249, 0.79, 1.603112),
        (-66.858, 0.04, None),
        (3.791, 0.49, 1.696797),
        (7.96, d5, None),  # 5
        (8.499, 0.15, 1.804),
        (1.32, 0.48, None),
        (-31.166, 0.13, 1.772499),
        (1.658, 0.21, None),
        (1.855, 0.4, 1.84666),  # 10
        (6.458, d11, None),
        (0.0, 0.26, None),
        (6.286, 0.19, 1.743997),
        (-6.357, d14, None),
        (1.488, 0.47, 1.804),  # 15
        (5.276, 0.07, None),
        (-4.519, 0.14, 1.84666),
        (1.626, 0.34, None),
        (-11.508, 0.3, 1.719995),
        (-2.06, 0.04, None),  # 20
        (3.171, 0.45, 1.725999),
        (-2.801, 0.13, 1.761821),
        (-6.405, d23, None),
        (0.0, 0.94, 1.51633),
        (0.0, d25, None),  # 25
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

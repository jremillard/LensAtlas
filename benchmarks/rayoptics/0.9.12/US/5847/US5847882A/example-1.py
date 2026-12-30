"""Zoom lens, 16 elements, 1 to 19.57 mm, f/1.85 to 3.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d14, d23, d25, d33
    1: (0.25, 6.23, 0.32, 2.75, 1.228589),
    2: (4.74, 1.74, 2.31, 0.76, 1.250539),
    3: (6.01, 0.47, 1.06, 2.01, 1.241827),
}


def rows(d6, d14, d23, d25, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (13.101, 0.33, 1.846659),  # 1
        (6.721, 0.29, None),
        (9.49, 0.95, 1.603112),
        (-89.131, 0.05, None),
        (5.414, 1.06, 1.603112),  # 5
        (88.678, d6, None),
        (25.128, 0.16, 1.882997),
        (1.503, 0.51, None),
        (-4.687, 0.16, 1.834807),
        (2.719, 0.27, None),  # 10
        (3.171, 0.61, 1.846659),
        (-7.254, 0.02, None),
        (-11.421, 0.16, 1.772499),
        (16.005, d14, None),
        (0.0, 0.46, None),  # 15
        (7.963, 0.89, 1.603112),
        (-4.826, 0.05, None),
        (3.208, 0.81, 1.603112),
        (-11.955, 0.07, None),
        (-6.226, 0.27, 1.834),  # 20
        (2.723, 0.06, None),
        (3.15, 0.69, 1.603112),
        (-5.406, d23, None),
        (-5.28, 0.19, 1.772499),
        (5.174, d25, None),  # 25
        (20.183, 0.82, 1.603112),
        (-4.42, 0.05, None),
        (3.072, 0.19, 1.846659),
        (2.09, 0.15, None),
        (2.222, 0.82, 1.51633),  # 30
        (-29.049, 0.55, None),
        (0.0, 1.18, 1.51633),
        (0.0, d33, None),  # 33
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

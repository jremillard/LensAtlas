"""Zoom lens, 18 elements, 36 to 342.08 mm, f/3.4 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d29, d32
    1: (1.9, 36.38, 3.41, 19.09, 12.46, 46.102118),
    2: (47.75, 14.1, 15.24, 7.26, 18.56, 62.27153),
    3: (71.9, 3.38, 20.46, 2.04, 1.99, 89.533493),
}


def rows(d5, d13, d19, d22, d29, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (150.932, 3.0, 1.834),  # 1
        (76.351, 9.0, 1.497),
        (-517.376, 0.2, None),
        (72.811, 6.8, 1.497),
        (666.312, d5, None),  # 5
        (2620.276, 1.9, 1.83481),
        (30.65, 6.4, None),
        (-82.213, 1.5, 1.804),
        (88.1, 1.0, None),
        (50.008, 5.5, 1.84666),  # 10
        (-49.858, 0.4, None),
        (-49.128, 1.5, 1.804),
        (72.028, d13, None),
        (0.0, 1.0, None),
        (79.236, 3.3, 1.60311),  # 15
        (-78.812, 0.2, None),
        (33.644, 5.2, 1.48749),
        (-60.612, 1.5, 1.84666),
        (205.705, d19, None),
        (-48.716, 1.5, 1.70154),  # 20
        (33.505, 3.8, 1.84666),
        (311.637, d22, None),
        (-92.861, 3.6, 1.5725),
        (-34.629, 0.2, None),
        (145.251, 3.5, 1.56384),  # 25
        (-84.507, 0.2, None),
        (43.361, 7.0, 1.497),
        (-32.77, 1.8, 1.834),
        (644.721, d29, None),
        (124.356, 3.2, 1.72825),  # 30
        (-96.916, 1.5, 1.804),
        (46.873, d32, None),  # 32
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

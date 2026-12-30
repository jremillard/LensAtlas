"""Zoom lens, 16 elements, 28.9 to 101.53 mm, f/3.63 to 4.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d15, d21, d24, d30
    1: (0.5, 2.21, 15.52, 2.31, 8.12, 41.54803),
    2: (11.26, 2.91, 8.99, 7.14, 3.29, 48.89932),
    3: (26.01, 5.87, 2.26, 10.18, 0.25, 55.78667),
}


def rows(d5, d9, d15, d21, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (97.387, 2.0, 1.846659),  # 1
        (53.704, 6.45, 1.696797),
        (285.841, 0.12, None),
        (45.288, 5.5, 1.696797),
        (133.19, d5, None),  # 5
        (67.158, 1.2, 1.804),
        (17.316, 4.75, None),
        (-214.243, 1.5, 1.698947),
        (-142.144, d9, None),
        (-65.466, 1.1, 1.882997),  # 10
        (22.588, 1.72, None),
        (25.191, 2.99, 1.846658),
        (-81.927, 0.36, None),
        (-50.106, 1.1, 1.806098),
        (155.874, d15, None),  # 15
        (0.0, 0.0, None),
        (25.211, 1.2, 1.846659),
        (13.902, 5.41, 1.603112),
        (-71.675, 0.12, None),
        (28.195, 1.75, 1.772499),  # 20
        (54.525, d21, None),
        (-53.616, 3.21, 1.755199),
        (-12.463, 1.1, 1.804),
        (-632.315, d24, None),
        (304.344, 5.06, 1.48749),  # 25
        (-18.198, 0.12, None),
        (72.084, 2.66, 1.696797),
        (-69.699, 2.75, None),
        (-18.477, 1.4, 1.846659),
        (-74.753, d30, None),  # 30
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

"""Zoom lens, 10 elements, 2.27 to 5.91 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.11  # no value depends on it

POSITIONS = {  # d6, d14, d23
    1: (19.14, 1.0, 4.311245),
    2: (3.09, 11.88, 4.311943),
}


def rows(d6, d14, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (31.217, 1.2, 1.755),  # 1
        (8.961, 5.02, None),
        (-68.721, 2.21, 1.84665),
        (-24.311, 0.3, None),
        (-37.946, 0.9, 1.804),  # 5
        (15.135, d6, None),
        (43.209, 2.12, 1.84665),
        (-17.642, 3.52, None),
        (-7.732, 2.85, 1.80517),
        (63.527, 0.06, None),  # 10
        (89.568, 3.57, 1.71299),
        (-9.899, 0.1, None),
        (32.611, 2.31, 1.71299),
        (-32.611, d14, None),
        (0.0, 2.0, None),  # 15
        (-8.194, 3.16, 1.78472),
        (12.179, 0.41, None),
        (35.41, 2.43, 1.804),
        (-11.632, 0.22, None),
        (11.904, 3.41, 1.71299),  # 20
        (-15.771, 1.0, None),
        (0.0, 3.3, 1.51633),
        (0.0, d23, None),  # 23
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
print(json.dumps(out))

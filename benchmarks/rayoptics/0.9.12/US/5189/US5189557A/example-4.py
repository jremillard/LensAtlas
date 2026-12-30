"""Zoom lens, 19 elements, 36.38 to 342.6 mm, f/3.4 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d29, d32, d34
    1: (1.91, 36.53, 3.21, 19.02, 12.21, 7.98, 37.703714),
    2: (47.76, 14.25, 14.8, 7.43, 17.91, 24.56, 37.706925),
    3: (71.91, 3.53, 19.89, 2.34, 2.05, 51.15, 37.671245),
}


def rows(d5, d13, d19, d22, d29, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (151.328, 3.0, 1.834),  # 1
        (76.323, 9.0, 1.497),
        (-517.234, 0.2, None),
        (73.048, 6.8, 1.497),
        (701.883, d5, None),  # 5
        (3688.551, 1.9, 1.83481),
        (30.295, 6.4, None),
        (-81.938, 1.5, 1.804),
        (86.344, 1.0, None),
        (50.054, 5.5, 1.84666),  # 10
        (-50.06, 0.4, None),
        (-48.791, 1.5, 1.804),
        (77.118, d13, None),
        (0.0, 1.0, None),
        (80.689, 3.3, 1.60311),  # 15
        (-78.145, 0.2, None),
        (33.922, 5.2, 1.48749),
        (-60.883, 1.5, 1.84666),
        (217.109, d19, None),
        (-48.964, 1.5, 1.70154),  # 20
        (33.635, 3.8, 1.84666),
        (306.347, d22, None),
        (-93.044, 3.6, 1.5725),
        (-34.64, 0.2, None),
        (149.086, 3.5, 1.56384),  # 25
        (-84.511, 0.2, None),
        (43.403, 7.0, 1.497),
        (-32.741, 1.8, 1.834),
        (727.72, d29, None),
        (119.953, 3.2, 1.72825),  # 30
        (-102.395, 1.5, 1.804),
        (45.937, d32, None),
        (800.0, 2.0, 1.60311),
        (500.0, d34, None),  # 34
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

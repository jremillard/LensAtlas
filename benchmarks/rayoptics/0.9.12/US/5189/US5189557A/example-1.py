"""Zoom lens, 19 elements, 36 to 342.5 mm, f/3.4 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d29, d34
    1: (2.09, 37.04, 3.45, 18.69, 14.4, 42.53339),
    2: (48.13, 14.23, 14.43, 7.14, 18.24, 61.57793),
    3: (72.39, 3.24, 19.19, 1.84, 2.28, 88.73765),
}


def rows(d5, d13, d19, d22, d29, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (150.45, 3.0, 1.834),  # 1
        (76.152, 9.0, 1.497),
        (-537.229, 0.2, None),
        (73.104, 6.8, 1.497),
        (702.421, d5, None),  # 5
        (4226.25, 1.9, 1.83481),
        (29.462, 6.4, None),
        (-80.4, 1.5, 1.804),
        (94.435, 1.0, None),
        (50.436, 5.5, 1.84666),  # 10
        (-52.893, 0.8, None),
        (-50.059, 1.5, 1.804),
        (91.811, d13, None),
        (0.0, 1.0, None),
        (76.029, 3.3, 1.60311),  # 15
        (-77.554, 0.2, None),
        (36.766, 5.2, 1.48749),
        (-62.813, 1.5, 1.84666),
        (226.016, d19, None),
        (-46.308, 1.5, 1.70154),  # 20
        (36.025, 3.8, 1.84666),
        (376.495, d22, None),
        (-93.921, 3.6, 1.5725),
        (-34.975, 0.2, None),
        (133.065, 3.5, 1.56384),  # 25
        (-88.913, 0.2, None),
        (46.989, 7.0, 1.497),
        (-33.873, 1.8, 1.834),
        (-1443.511, d29, None),
        (362.189, 1.5, 1.804),  # 30
        (45.926, 2.0, None),
        (274.615, 1.5, 1.7725),
        (87.145, 3.0, 1.78472),
        (0.0, d34, None),  # 34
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

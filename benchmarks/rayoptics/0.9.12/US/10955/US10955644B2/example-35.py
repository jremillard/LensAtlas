"""US10955644B2/example-35: zoom lens, 29 elements, 188.95 to 484.05 mm, f/5.6 to 5.67. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, d5, d10, d17, d21, d23
    1: (188.95, 5.6, 32.62, 56.99, 4.82, 8.02, 8.55),
    2: (302.48, 5.59, 49.15, 30.71, 10.22, 5.84, 15.07),
    3: (484.05, 5.67, 57.3, 2.5, 20.61, 1.8, 28.79),
}


def rows(d5, d10, d17, d21, d23):
    """Surfaces 1 to 49: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (132.926, 10.0, (1.48749, 70.23)),  # 1
        (-1700.958, 9.25, None),
        (107.749, 3.0, (1.65412, 39.68)),
        (62.991, 13.2, (1.43875, 94.66)),
        (372.262, d5, None),  # 5
        (405.033, 1.8, (1.497, 81.54)),
        (34.236, 4.46, (1.84666, 23.78)),
        (45.364, 13.49, None),
        (-72.34, 1.55, (1.6779, 50.72)),
        (267.419, d10, None),  # 10
        (144.312, 5.7, (1.497, 81.54)),
        (-124.886, 0.3, None),
        (45.444, 6.7, (1.497, 81.54)),
        (193.417, 2.07, None),
        (65.194, 1.5, (1.91082, 35.25)),  # 15
        (30.222, 9.3, (1.497, 81.54)),
        (116791.487, d17, None),
        (0.0, 1.0, None),  # 18: stop
        (64.834, 5.5, (1.58267, 46.42)),
        (-67.122, 1.1, (1.883, 40.76)),  # 20
        (-430.717, d21, None),
        (-1131.367, 1.0, (1.717, 47.92)),
        (54.918, d23, None),
        (33.18, 2.0, (1.48749, 70.23)),
        (32.76, 8.24, None),  # 25
        (-67.263, 1.9, (1.85478, 24.8)),
        (-32.526, 0.8, (1.48749, 70.23)),
        (43.088, 2.1, None),
        (-49.165, 0.8, (1.5725, 57.74)),
        (198.026, 12.71, None),  # 30
        (86.35, 4.2, (1.53172, 48.84)),
        (-43.735, 0.3, None),
        (134.401, 4.0, (1.58144, 40.75)),
        (-39.696, 1.0, (2.001, 29.13)),
        (-103.563, 5.88, None),  # 35
        (16.737, 4.2, (1.51742, 52.43)),
        (101.714, 0.3, None),
        (26.512, 3.3, (1.68893, 31.07)),
        (-431.062, 1.0, (1.8515, 40.78)),
        (15.2, 4.97, None),  # 40
        (621.116, 1.0, (1.92286, 20.88)),
        (10.095, 7.5, (1.75211, 25.05)),
        (-13.281, 1.0, (1.91082, 35.25)),
        (34.124, 0.3, None),
        (25.062, 3.2, (1.69895, 30.13)),  # 45
        (-163.374, 6.91, None),
        (53.236, 5.51, (1.6398, 34.46)),
        (-55.124, 1.2, (2.001, 29.13)),
        (160.867, 27.74, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))

"""US10955644B2/example-33: zoom lens, 28 elements, 190.19 to 487.23 mm, f/5.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, d5, d10, d17, d21, d23
    1: (190.19, 5.72, 33.03, 57.2, 4.63, 8.11, 15.71),
    2: (304.45, 5.71, 49.18, 30.89, 10.85, 5.78, 21.97),
    3: (487.23, 5.72, 57.74, 2.51, 20.53, 1.8, 36.09),
}


def rows(d5, d10, d17, d21, d23):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (125.084, 10.0, (1.48749, 70.23)),  # 1
        (-5323.708, 11.64, None),
        (108.564, 3.0, (1.65412, 39.68)),
        (61.018, 13.54, (1.43875, 94.66)),
        (401.982, d5, None),  # 5
        (302.147, 1.8, (1.497, 81.54)),
        (33.099, 4.32, (1.84666, 23.78)),
        (43.904, 14.83, None),
        (-70.516, 1.55, (1.6779, 50.72)),
        (290.538, d10, None),  # 10
        (211.364, 5.5, (1.497, 81.54)),
        (-128.471, 0.3, None),
        (45.364, 6.7, (1.497, 81.54)),
        (220.409, 3.49, None),
        (58.608, 1.5, (1.91082, 35.25)),  # 15
        (29.036, 8.7, (1.497, 81.54)),
        (359.483, d17, None),
        (0.0, 4.98, None),  # 18: stop
        (60.436, 5.5, (1.57135, 52.95)),
        (-60.23, 1.1, (1.883, 40.76)),  # 20
        (-215.358, d21, None),
        (-1463.883, 1.0, (1.717, 47.92)),
        (51.486, d23, None),
        (-53.854, 1.9, (1.85478, 24.8)),
        (-28.92, 0.8, (1.48749, 70.23)),  # 25
        (47.015, 2.03, None),
        (-55.501, 0.8, (1.5725, 57.74)),
        (130.815, 13.43, None),
        (65.955, 4.5, (1.53172, 48.84)),
        (-50.967, 0.3, None),  # 30
        (101.308, 4.1, (1.58144, 40.75)),
        (-41.429, 1.0, (2.001, 29.13)),
        (-108.065, 3.18, None),
        (17.484, 4.2, (1.51742, 52.43)),
        (71.565, 1.23, None),  # 35
        (30.544, 2.62, (1.68893, 31.07)),
        (222.321, 0.9, (1.8515, 40.78)),
        (16.519, 5.91, None),
        (74.368, 0.9, (1.92286, 20.88)),
        (10.175, 7.9, (1.75211, 25.05)),  # 40
        (-14.669, 0.9, (1.91082, 35.25)),
        (28.818, 0.3, None),
        (22.013, 2.9, (1.69895, 30.13)),
        (267.121, 5.47, None),
        (58.068, 5.99, (1.60342, 38.03)),  # 45
        (-37.0, 1.2, (2.001, 29.13)),
        (494.125, 27.52, None),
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

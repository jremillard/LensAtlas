"""US10168514B2/example-5: zoom lens, 22 elements, 15.04 to 30.07 mm, f/2.81 to 2.82. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, d13, d15, d22, d24
    1: (15.04, 2.81, 1.5, 1.03, 22.58, 13.48),
    2: (24.06, 2.82, 16.45, 7.29, 8.21, 6.65),
    3: (30.07, 2.82, 24.1, 9.42, 3.77, 1.3),
}


def rows(d13, d15, d22, d24):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.62031, 2.30005, (1.949521, 33.05)),  # 1
        (33.55709, 12.80096, None),
        (17774.08323, 2.55145, (1.949953, 33)),
        (48.77444, 16.38648, None),
        (47.25809, 4.00083, (1.900321, 20.25)),  # 5
        (54.64595, 6.88748, None),
        (6086.25376, 6.91509, (1.498133, 81.35)),
        (-121.03277, 4.71587, None),
        (-1992.16137, 2.76982, (1.727392, 30.22)),
        (41.841, 13.12012, (1.496408, 83.04)),  # 10
        (-157.26286, 0.12018, None),
        (91.22552, 6.4372, (1.849215, 43.87)),
        (-117.22381, d13, None),
        (73.4117, 3.84485, (1.592824, 68.62)),
        (-221.58782, d15, None),  # 15
        (60.15039, 1.4, (1.884426, 39.56)),
        (27.3224, 6.27678, None),
        (-44.86932, 1.32764, (1.43875, 94.66)),
        (29.79551, 3.20898, None),
        (33.82389, 5.61024, (1.592701, 35.31)),  # 20
        (-44.0733, 1.18168, (1.592824, 68.62)),
        (560.27952, d22, None),
        (-26.17302, 1.15036, (1.743039, 46.08)),
        (-50.26395, d24, None),
        (0.0, 3.89485, None),  # 25: stop
        (168.20262, 4.68647, (1.893976, 22.43)),
        (-89.33131, 2.51678, None),
        (33.85867, 8.90299, (1.496999, 81.54)),
        (-31.74252, 1.10794, (1.923069, 35.24)),
        (350.07661, 7.85137, None),  # 30
        (143.67744, 5.98992, (1.750932, 43.62)),
        (-47.84735, 1.0, None),
        (45.68984, 1.10099, (1.953748, 32.32)),
        (18.23027, 5.5486, (1.753938, 52.44)),
        (179.72572, 0.3116, None),  # 35
        (37.98016, 12.14872, (1.43875, 94.66)),
        (-24.96656, 1.01177, (2.001003, 29.13)),
        (26.69269, 0.83583, None),
        (39.93458, 6.64945, (1.473253, 62.4)),
        (-57.6739, 0.0, None),  # 40
        (0.0, 2.3, (1.51633, 64.14)),
        (0.0, 20.23794, None),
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

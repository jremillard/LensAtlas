"""US11567307B2/example-5: zoom lens, 27 elements, 65 to 1948.7 mm, f/5.04 to 13.24. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32

POSITIONS = {  # focal length, F-number, d9, d21, d31
    1: (65.0, 5.04, 99.5957, 208.6796, 7.8576),
    2: (355.8, 6.5, 200.613, 87.2769, 28.2431),
    3: (1948.7, 13.24, 241.8335, 1.688, 72.6114),
}


def rows(d9, d21, d31):
    """Surfaces 1 to 49: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (285.3397, 26.0, (1.43875, 94.94)),  # 1
        (-271.1864, 3.0, None),
        (-276.7274, 1.5, (1.53996, 59.46)),
        (173.0361, 22.0, (1.43875, 94.94)),
        (-1754.0451, 0.5, None),  # 5
        (294.4781, 15.0, (1.618, 63.33)),
        (640.1696, 2.0, None),
        (227.0029, 18.0, (1.43875, 94.94)),
        (295.02, d9, None),
        (53.1029, 6.0, (1.7725, 49.6)),  # 10
        (291.2663, 1.0, None),
        (63.3709, 1.0, (1.51633, 64.14)),
        (31.6812, 6.0, None),
        (279.0751, 3.0, (1.92286, 18.9)),
        (-389.6594, 1.5, (1.51742, 52.43)),  # 15
        (38.3318, 1.5, None),
        (42.3385, 7.0, (1.51633, 64.14)),
        (-41.9571, 1.0, (1.497, 81.54)),
        (55.7579, 4.0, None),
        (-65.3713, 1.5, (1.883, 40.76)),  # 20
        (58.9574, d21, None),
        (55.0159, 6.0, (1.43875, 94.94)),
        (-90.8292, 0.1202, None),
        (47.4574, 1.0, (1.90366, 31.34)),
        (34.9737, 6.0, (1.43875, 94.94)),  # 25
        (-129.923, 0.12, None),
        (68.7785, 3.0, (1.6968, 55.53)),
        (838.8993, 1.5, None),
        (-99.2717, 1.0, (1.691, 54.82)),
        (25.1557, 6.0, (1.67003, 47.23)),  # 30
        (76.5115, d31, None),
        (0.0, 2.1937, None),  # 32: stop
        (232.5001, 0.6, (1.883, 40.76)),
        (39.6194, 3.0, (1.7847, 26.29)),
        (103.5188, 1.0, None),  # 35
        (40.9441, 0.8, (1.6516, 58.55)),
        (29.833, 0.5, None),
        (22.1999, 4.01, (1.43875, 94.94)),
        (-52.2056, 0.8, (1.7725, 49.6)),
        (47.9704, 24.4259, None),  # 40
        (22.0685, 3.0, (1.6727, 32.1)),
        (-40.2132, 0.1, None),
        (-99.3795, 3.0, (1.48749, 70.24)),
        (-18.7907, 1.0, (1.883, 40.76)),
        (-57.076, 0.02, None),  # 45
        (84.0523, 0.8, (1.741, 52.64)),
        (12.1765, 4.0486, None),
        (0.0, 1.2, (1.51633, 64.14)),
        (0.0, 36.3965, None),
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

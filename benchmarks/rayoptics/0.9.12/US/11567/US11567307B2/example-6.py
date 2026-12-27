"""US11567307B2/example-6: zoom lens, 29 elements, 65.2 to 1956.8 mm, f/5.1 to 13.25. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32

POSITIONS = {  # focal length, F-number, d9, d21, d31
    1: (65.2, 5.1, 98.9661, 209.151, 3.0347),
    2: (357.2, 6.47, 199.3827, 87.6268, 24.1423),
    3: (1956.8, 13.25, 240.0178, 1.6258, 69.5083),
}


def rows(d9, d21, d31):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (264.5194, 27.0, (1.43875, 94.94)),  # 1
        (-250.2853, 3.0, None),
        (-251.6786, 1.5, (1.53996, 59.46)),
        (162.2748, 20.0, (1.43875, 94.94)),
        (-3374.8099, 0.5, None),  # 5
        (249.724, 15.0, (1.618, 63.33)),
        (535.8382, 2.0, None),
        (238.1637, 15.0, (1.43875, 94.94)),
        (295.0791, d9, None),
        (56.3269, 7.0, (1.7725, 49.6)),  # 10
        (1021.3101, 1.0, None),
        (85.3713, 1.0, (1.51633, 64.14)),
        (32.3783, 6.0, None),
        (295.7935, 3.0, (1.92286, 18.9)),
        (-368.9432, 1.5, (1.51742, 52.43)),  # 15
        (43.5365, 1.5, None),
        (49.9417, 1.0, (1.497, 81.54)),
        (16.6525, 9.0, (1.51633, 64.14)),
        (88.3843, 4.0, None),
        (-55.1887, 2.0, (1.883, 40.76)),  # 20
        (55.5032, d21, None),
        (53.6069, 4.8214, (1.43875, 94.94)),
        (-209.3065, 0.1202, None),
        (59.6751, 1.0, (1.90366, 31.34)),
        (35.4842, 6.0, (1.43875, 94.94)),  # 25
        (-146.6139, 0.12, None),
        (75.1191, 3.0, (1.6968, 55.53)),
        (586.1434, 1.5, None),
        (-190.2983, 1.0, (1.691, 54.82)),
        (22.226, 7.0, (1.67003, 47.23)),  # 30
        (303.6294, d31, None),
        (0.0, 2.1937, None),  # 32: stop
        (91.4457, 0.6, (1.883, 40.76)),
        (71.4219, 3.0, (1.7847, 26.29)),
        (167.9605, 1.0, None),  # 35
        (36.6878, 0.8, (1.6516, 58.55)),
        (31.0475, 1.0, None),
        (35.4957, 4.01, (1.43875, 94.94)),
        (-53.9402, 0.8, (1.7725, 49.6)),
        (43.8164, 23.0881, None),  # 40
        (26.3851, 3.0, (1.6727, 32.1)),
        (-43.5851, 0.1, None),
        (-193.9217, 3.0, (1.48749, 70.24)),
        (-19.0747, 1.0, (1.883, 40.76)),
        (-50.1084, 0.5, None),  # 45
        (41.1985, 0.8, (1.741, 52.64)),
        (11.4276, 2.0, None),
        (-41.2045, 0.8, (1.804, 46.53)),
        (-50.5723, 2.5, (1.43875, 94.94)),
        (-495.6157, 5.0, None),  # 50
        (0.0, 1.2, (1.51633, 64.14)),
        (0.0, 36.1575, None),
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

"""US11567307B2/example-4: zoom lens, 30 elements, 26 to 1482.2 mm, f/4 to 9.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33

POSITIONS = {  # focal length, F-number, d10, d22, d32
    1: (26.0, 4.0, 20.0109, 236.1068, 11.7659),
    2: (196.3, 4.82, 135.6393, 96.1321, 36.1121),
    3: (1482.2, 9.93, 173.4997, 1.3915, 92.9923),
}


def rows(d10, d22, d32):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (354.4124, 28.0, (1.43875, 94.94)),  # 1
        (-198.7344, 3.0, None),
        (-198.9426, 2.0, (1.53996, 59.46)),
        (170.6499, 23.0, (1.43875, 94.94)),
        (-1489.7161, 0.5, None),  # 5
        (220.0292, 14.0, (1.618, 63.33)),
        (1102.061, 0.5, None),
        (184.3961, 1.5, (1.67003, 47.23)),
        (141.3399, 16.0, (1.43875, 94.94)),
        (334.3144, d10, None),  # 10
        (57.5771, 7.0, (1.7725, 49.6)),
        (338.3425, 1.5, None),
        (93.3552, 1.0, (1.51633, 64.14)),
        (30.0525, 6.5, None),
        (280.1305, 3.0, (1.92286, 18.9)),  # 15
        (-212.7253, 1.5, (1.51742, 52.43)),
        (42.3543, 1.5, None),
        (39.4746, 1.0, (1.497, 81.54)),
        (16.1131, 6.5, (1.51633, 64.14)),
        (45.4957, 4.0, None),  # 20
        (-57.3257, 1.5, (1.883, 40.76)),
        (61.2044, d22, None),
        (58.2651, 4.8214, (1.43875, 94.94)),
        (-205.493, 0.1202, None),
        (77.7181, 1.0, (1.90366, 31.34)),  # 25
        (41.605, 5.0, (1.43875, 94.94)),
        (-135.2612, 0.12, None),
        (80.4224, 3.0, (1.6968, 55.53)),
        (-279.55, 1.5, None),
        (-141.8574, 1.0, (1.691, 54.82)),  # 30
        (22.3833, 8.0, (1.67003, 47.23)),
        (275.8818, d32, None),
        (0.0, 2.1937, None),  # 33: stop
        (216.6916, 0.6, (1.883, 40.76)),
        (35.8329, 3.0, (1.7847, 26.29)),  # 35
        (242.3271, 1.0, None),
        (41.3933, 0.8, (1.6516, 58.55)),
        (32.5808, 0.02, None),
        (21.6789, 4.01, (1.43875, 94.94)),
        (-35.7917, 0.8, (1.7725, 49.6)),  # 40
        (31.8185, 22.1788, None),
        (33.7876, 3.0, (1.6727, 32.1)),
        (-31.3415, 0.1, None),
        (165.1396, 3.0, (1.48749, 70.24)),
        (-18.7941, 1.0, (1.883, 40.76)),  # 45
        (-64.5585, 0.02, None),
        (14.2943, 0.8, (1.741, 52.64)),
        (10.3719, 2.0, None),
        (-35.129, 0.8, (1.804, 46.53)),
        (24.0596, 2.5, (1.43875, 94.94)),  # 50
        (-23.3141, 5.0, None),
        (0.0, 1.2, (1.51633, 64.14)),
        (0.0, 29.6299, None),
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

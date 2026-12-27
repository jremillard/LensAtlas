"""US11567307B2/example-3: zoom lens, 30 elements, 26 to 1483.3 mm, f/4.09 to 12.51. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34

POSITIONS = {  # focal length, F-number, d11, d23, d33
    1: (26.0, 4.09, 17.7462, 257.9358, 9.1484),
    2: (196.5, 5.34, 139.2476, 107.564, 38.0188),
    3: (1483.3, 12.51, 178.2565, 2.6487, 103.9252),
}


def rows(d11, d23, d33):
    """Surfaces 1 to 54: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (238.3732, 22.0, (1.43875, 94.94)),  # 1
        (-161.2457, 4.0, None),
        (-155.4722, 3.0, (1.51633, 64.14)),
        (1036.2284, 2.0, None),
        (184.5109, 12.0, (1.6968, 55.53)),  # 5
        (2243.9702, 0.5, None),
        (398.9216, 1.5, (1.67003, 47.23)),
        (101.252, 18.0, (1.43875, 94.94)),
        (319.2713, 0.5, None),
        (121.6904, 12.0, (1.43875, 94.94)),  # 10
        (153.3566, d11, None),
        (163.9393, 4.0, (1.6779, 55.34)),
        (-181.8297, 1.0, None),
        (152.1124, 1.0, (1.58913, 61.13)),
        (102.2663, 3.0, None),  # 15
        (150.9846, 3.0, (1.92286, 18.9)),
        (-199.4882, 1.5, (1.54814, 45.78)),
        (85.3113, 3.0, None),
        (-113.7129, 1.0, (1.497, 81.54)),
        (51.2189, 5.0, (1.51633, 64.14)),  # 20
        (25.1968, 5.0, None),
        (-32.5218, 2.0, (1.741, 52.64)),
        (-97.8041, d23, None),
        (68.4997, 4.8214, (1.43875, 94.94)),
        (-115.567, 0.1202, None),  # 25
        (85.645, 1.0, (1.90366, 31.34)),
        (38.8286, 4.5, (1.43875, 94.94)),
        (-151.9851, 0.12, None),
        (84.8198, 3.0, (1.6968, 55.53)),
        (147.062, 2.0, None),  # 30
        (-4008.0448, 1.0, (1.63854, 55.38)),
        (33.4654, 5.0, (1.72, 41.98)),
        (231.1693, d33, None),
        (0.0, 2.1937, None),  # 34: stop
        (107.0101, 0.6, (1.883, 40.76)),  # 35
        (35.265, 3.0, (1.74, 28.3)),
        (226.4375, 1.0, None),
        (39.0957, 0.8, (1.651, 56.16)),
        (34.7135, 0.5, None),
        (22.1005, 3.51, (1.43875, 94.94)),  # 40
        (-84.1553, 0.8, (1.713, 53.87)),
        (30.1678, 38.3445, None),
        (71.0745, 2.5, (1.6727, 32.1)),
        (-34.7544, 0.1, None),
        (2066.7097, 2.5, (1.48749, 70.24)),  # 45
        (-21.167, 1.0, (1.883, 40.76)),
        (-99.1392, 0.5, None),
        (15.1632, 1.0, (1.713, 53.87)),
        (11.5637, 1.5, None),
        (84.7449, 0.8, (1.755, 52.32)),  # 50
        (20.6994, 3.0, (1.43875, 94.94)),
        (47.2681, 5.0, None),
        (0.0, 1.2, (1.51633, 64.14)),
        (0.0, 18.3942, None),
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

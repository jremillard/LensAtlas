"""US10146031B2/example-3: zoom lens, 23 elements, 12.321 to 492.842 mm, f/3.62 to 4.61. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, d8, d16, d24
    1: (12.321, 3.62, 4.505, 150.499, 1.98),
    2: (65.893, 3.62, 72.11, 69.023, 15.85),
    3: (492.842, 4.61, 101.47, 4.483, 51.03),
}


def rows(d8, d16, d24):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (130.45206, 5.323, (1.5168, 64.2)),  # 1
        (79.58831, 23.767, (1.497, 81.54)),
        (-537.92082, 0.43, None),
        (122.021, 5.334, (1.70154, 41.24)),
        (68.68959, 18.714, (1.497, 81.54)),  # 5
        (26368.39073, 2.85, None),
        (-378.67973, 5.0, (1.7859, 44.2)),
        (2286.86426, d8, None),
        (962.03985, 1.01, (1.7432, 49.34)),
        (19.42413, 6.448, (1.80518, 25.42)),  # 10
        (47.93096, 3.028, None),
        (-219.91624, 1.2, (1.7725, 49.6)),
        (49.09829, 4.076, None),
        (-50.79197, 3.123, (1.80518, 25.42)),
        (-28.20582, 3.033, (1.7725, 49.6)),  # 15
        (-314.62397, d16, None),
        (71.68965, 6.48, (1.43875, 94.66)),
        (-73.12048, 0.1, None),
        (78.99175, 1.908, (1.801, 34.97)),
        (36.4193, 4.565, (1.497, 81.54)),  # 20
        (-138.49475, 0.1, None),
        (60.79088, 4.412, (1.497, 81.54)),
        (-57.20449, 1.0, (1.6968, 55.53)),
        (-417.98626, d24, None),
        (0.0, 2.921, None),  # 25: stop
        (-42.61473, 2.654, (1.63139, 59.93)),
        (21.78008, 7.395, (1.673, 38.15)),
        (42.39932, 14.257, None),
        (-1288.39688, 4.367, (1.51633, 64.14)),
        (-30.4743, 11.223, None),  # 30
        (2213.99644, 2.521, (1.497, 81.54)),
        (-111.15843, 6.131, None),
        (-29.97297, 4.465, (1.497, 81.54)),
        (-87.40361, 6.997, None),
        (38.41224, 2.95, (1.60342, 38.03)),  # 35
        (-65.75061, 0.166, None),
        (38.64831, 1.0, (1.801, 34.97)),
        (14.27395, 3.995, (1.43875, 94.66)),
        (134.85299, 15.0, None),
        (0.0, 1.5, (1.5168, 64.2)),  # 40
        (0.0, 12.79, None),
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
    # From surface 39, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[38:-1])
    )
print(json.dumps(out))

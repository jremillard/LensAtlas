"""US11947093B2/example-4: zoom lens, 23 elements, 8.281 to 309.094 mm, f/1.85 to 4.65. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d8, d17, d20, d26, d29, d33, d41
    1: (8.281, 1.85, 1.102, 62.007, 8.217, 5.983, 37.392, 0.75, 4.775),
    2: (159.402, 2.4, 58.633, 3.009, 1.126, 14.541, 37.392, 0.75, 4.775),
    3: (16.057, 3.6, 1.102, 62.007, 8.217, 29.478, 1.113, 2.145, 16.165),
    4: (309.094, 4.65, 58.633, 3.009, 1.126, 38.035, 1.113, 2.145, 16.165),
}


def rows(d8, d17, d20, d26, d29, d33, d41):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (445.83876, 2.4, (1.87273, 27.42)),  # 1
        (95.00059, 1.5, None),
        (99.65234, 10.75, (1.437, 95.1)),
        (-365.94099, 0.12, None),
        (99.17873, 8.5, (1.58496, 69.89)),  # 5
        (-1122.97636, 0.12, None),
        (69.41082, 6.25, (1.76385, 48.49)),
        (175.84744, d8, None),
        (156.11514, 0.82, (2.00101, 29.13)),
        (17.80824, 5.35, None),  # 10
        (331.75632, 0.7, (1.86234, 41.77)),
        (112.69595, 1.625, None),
        (-202.83158, 5.285, (1.89891, 20.05)),
        (-20.29817, 0.74, (1.9, 38)),
        (74.58883, 0.375, None),  # 15
        (33.02673, 2.429, (1.79595, 26.65)),
        (115.1914, d17, None),
        (-31.66296, 0.75, (1.89345, 33.34)),
        (42.81941, 2.05, (1.98592, 16.49)),
        (-620.05314, d20, None),  # 20
        (0.0, 2.0, None),  # 21: stop
        (-180.6301, 2.5, (1.7815, 44.59)),
        (-39.41709, 0.12, None),
        (46.24126, 5.088, (1.56958, 62.32)),
        (-39.33897, 0.92, (1.95209, 19.18)),  # 25
        (-101.14186, d26, None),
        (-8083.72763, 3.603, (1.80063, 24.97)),
        (-32.05378, 2.0, (1.89051, 38.95)),
        (66.06661, d29, None),
        (43.39054, 7.0, (1.53821, 47.84)),  # 30
        (-87.98525, 0.194, None),
        (35.79688, 6.135, (1.53587, 51.58)),
        (-1875.42274, d33, None),
        (164.35584, 4.554, (1.59319, 61.42)),
        (-44.62962, 1.974, (1.69244, 42.8)),  # 35
        (24.10721, 1.835, None),
        (35.73223, 8.13, (1.53141, 76.91)),
        (-25.0436, 1.434, (1.89999, 32.84)),
        (-327.19439, 0.12, None),
        (52.14169, 2.807, (1.516, 64.38)),  # 40
        (-226.03301, d41, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 5.504, None),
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

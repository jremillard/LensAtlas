"""US11187877B2/example-2: zoom lens, 28 elements, 10.003 to 405.111 mm, f/2.06 to 3.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28

POSITIONS = {  # focal length, F-number, d10, d12, d17, d22, d27, d41, d51
    1: (10.003, 2.06, 1.2, 1.5, 36.985, 104.216, 5.008, 52.194, 5.0),
    2: (38.346, 2.06, 0.796, 81.384, 1.35, 48.276, 17.103, 52.191, 5.003),
    3: (405.111, 3.85, 12.178, 121.772, 4.891, 8.672, 1.395, 52.194, 5.0),
}


def rows(d10, d12, d17, d22, d27, d41, d51):
    """Surfaces 1 to 54: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (536.26299, 3.0, (1.83481, 42.74)),  # 1
        (145.10949, 1.5, None),
        (145.31454, 13.778, (1.43387, 95.18)),
        (-16443.96163, 12.193, None),
        (282.29583, 6.699, (1.43387, 95.18)),  # 5
        (4131608.75756, 0.12, None),
        (179.37816, 9.688, (1.43387, 95.18)),
        (-4906488.65949, 0.12, None),
        (134.16532, 11.869, (1.43387, 95.18)),
        (2777777.77778, d10, None),  # 10
        (0.0, 2.55, (1.43875, 94.66)),
        (1011.80105, d12, None),
        (-1241.01658, 1.1, (1.883, 40.76)),
        (31.53861, 5.723, None),
        (-74.91246, 3.939, (1.89286, 20.36)),  # 15
        (-26.95121, 0.97, (1.77891, 50.11)),
        (-692.8244, d17, None),
        (-271.50303, 1.2, (1.89069, 38.93)),
        (82.94205, 6.618, None),
        (65.79185, 5.01, (1.70593, 29.7)),  # 20
        (-202.05069, 0.96, (1.95169, 32.56)),
        (375.91532, d22, None),
        (-181.92824, 2.931, (1.86694, 21.67)),
        (-49.33093, 0.96, (1.9, 36.66)),
        (-180.40603, 2.007, None),  # 25
        (-65.96601, 1.25, (1.883, 40.76)),
        (-253.84368, d27, None),
        (0.0, 0.746, None),  # 28: stop
        (252.85135, 4.139, (1.74402, 54.11)),
        (-79.87511, 0.621, None),  # 30
        (325.79906, 3.092, (1.57789, 71.15)),
        (-110.18324, 0.306, None),
        (201.24582, 3.199, (1.72044, 56.63)),
        (-162.33564, 0.348, None),
        (96.03836, 6.337, (1.59005, 69.09)),  # 35
        (-59.05046, 1.28, (1.84861, 23.3)),
        (600.83826, 4.996, None),
        (-84.41332, 1.0, (1.81197, 46.8)),
        (62.9437, 3.644, None),
        (43.62913, 2.078, (1.89999, 20)),  # 40
        (66.82517, d41, None),
        (310.33041, 1.96, (1.84188, 31.66)),
        (-104.99365, 3.356, None),
        (87.34371, 1.05, (1.8831, 38.85)),
        (25.96553, 6.386, (1.63246, 63.77)),  # 45
        (-159.67834, 1.0, None),
        (-74.88038, 3.683, (1.48749, 70.24)),
        (-23.86444, 1.692, (1.78943, 47.13)),
        (-249.80868, 2.063, None),
        (187.61999, 6.114, (1.48749, 70.24)),  # 50
        (-34.58284, d51, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 13.591, None),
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

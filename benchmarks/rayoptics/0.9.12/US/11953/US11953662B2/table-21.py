"""US11953662B2/table-21: zoom lens, 22 elements, 102.81 to 175.49 mm, f/4.6 to 5.1. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, d6, d17, d22, d23, d26, d33, d41, d43
    1: (102.81, 4.6, 1.5, 34.707, 1.61, 7.6, 19.53, 9.051, 67.068, 1.005125),
    2: (200.4, 5.1, 62.048, 21.732, 3.147, 24.525, 14.043, 6.543, 69.577, 1.003889),
    3: (388.73, 5.8, 91.383, 1.4, 15.0, 42.546, 4.5, 1.35, 74.771, 1.009958),
    4: (90.17, 4.7, 1.5, 34.707, 1.61, 3.659, 23.471, 11.022, 65.098, -11.356099),
    5: (140.65, 4.8, 62.048, 21.732, 3.147, 18.544, 20.024, 12.524, 63.596, -30.695128),
    6: (175.49, 5.1, 91.383, 1.4, 15.0, 34.233, 12.813, 17.976, 58.145, -56.715134),
}


def rows(d6, d17, d22, d23, d26, d33, d41, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (159.104, 5.0, (1.62299, 58.2)),  # 1
        (621.728, 0.15, None),
        (139.567, 2.7, (1.65412, 39.7)),
        (74.943, 0.11, None),
        (74.411, 10.78, (1.43875, 95)),  # 5
        (4055.45, d6, None),
        (-1043.5, 1.0, (1.72916, 54.1)),
        (69.066, 1.8, None),
        (68.043, 2.8, (1.56873, 63.1)),
        (269.674, 2.0, None),  # 10
        (163.927, 3.0, (1.7495, 35.3)),
        (-278.677, 2.22, None),
        (374.11, 1.55, (1.7725, 49.6)),
        (62.928, 5.4, None),
        (-60.06, 1.55, (1.618, 63.4)),  # 15
        (79.762, 3.0, (1.85478, 24.8)),
        (440.496, d17, None),
        (137.356, 5.44, (1.43387, 95.2)),
        (-54.236, 0.18, None),
        (86.333, 5.97, (1.51742, 52.4)),  # 20
        (-53.578, 1.6, (1.90366, 31.3)),
        (-310.697, d22, None),
        (0.0, d23, None),  # 23: stop
        (-44.849, 1.4, (1.5927, 35.3)),
        (49.039, 3.87, (1.78472, 25.7)),  # 25
        (-156.373, d26, None),
        (-3454.538, 2.72, (1.762, 40.1)),
        (-60.107, 0.16, None),
        (62.624, 4.74, (1.48749, 70.2)),
        (-44.665, 1.4, (1.84666, 23.8)),  # 30
        (-907.368, 0.15, None),
        (57.486, 2.93, (1.72916, 54.7)),
        (249.753, d33, None),
        (65.638, 1.2, (1.883, 40.8)),
        (25.33, 4.08, None),  # 35
        (-88.678, 2.53, (1.80518, 25.4)),
        (-35.576, 1.33, None),
        (-35.215, 1.2, (1.72916, 54.7)),
        (50.093, 4.3, None),
        (50.364, 4.11, (1.65412, 39.7)),  # 40
        (-180.902, d41, None),
        (0.0, 1.5, (1.51633, 64.1)),
        (0.0, d43, None),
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
    # From surface 41, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[40:-1])
    )
print(json.dumps(out))

"""US10955644B2/example-25: zoom lens, 23 elements, 156.01 to 402.33 mm, f/4.78 to 5.31. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d10, d22, d25
    1: (156.01, 4.78, 5.65, 74.5, 18.59, 8.82),
    2: (246.27, 5.13, 42.72, 37.43, 15.25, 12.16),
    3: (402.33, 5.31, 79.25, 0.9, 2.6, 24.82),
}


def rows(d5, d10, d22, d25):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (155.309, 9.9, (1.48749, 70.23)),  # 1
        (-1244.269, 0.4, None),
        (129.584, 3.0, (1.72047, 34.71)),
        (77.032, 13.27, (1.43875, 94.66)),
        (747.299, d5, None),  # 5
        (-796.282, 2.5, (1.63854, 55.38)),
        (51.302, 7.5, (1.84666, 23.78)),
        (78.802, 5.76, None),
        (-122.433, 1.8, (1.48749, 70.23)),
        (-920.834, d10, None),  # 10
        (50.86, 7.17, (1.72047, 34.71)),
        (270.61, 4.29, None),
        (43.089, 7.03, (1.497, 81.54)),
        (-1155.646, 2.0, (1.834, 37.16)),
        (39.393, 20.0, None),  # 15
        (0.0, 6.64, None),  # 16: stop
        (85.967, 2.0, (1.8081, 22.76)),
        (30.974, 10.18, (1.497, 81.54)),
        (-41.778, 3.5, (1.7725, 49.6)),
        (-115.653, 5.09, None),  # 20
        (45.463, 4.81, (1.8, 29.84)),
        (762.338, d22, None),
        (-1571.184, 1.0, (1.6968, 55.53)),
        (22.426, 2.0, (1.85478, 24.8)),
        (29.042, d25, None),  # 25
        (84.585, 1.0, (1.6727, 32.1)),
        (41.679, 3.79, None),
        (41.64, 4.22, (1.51633, 64.14)),
        (-51.115, 3.0, None),
        (68.66, 3.0, (1.85478, 24.8)),  # 30
        (-148.561, 1.0, (1.618, 63.4)),
        (33.859, 2.42, None),
        (-73.521, 1.0, (1.6968, 55.53)),
        (57.077, 3.0, None),
        (49.078, 3.5, (1.55032, 75.5)),  # 35
        (326.783, 30.0, None),
        (75.633, 5.0, (1.738, 32.26)),
        (-29.494, 1.5, (1.8081, 22.76)),
        (532.928, 28.77, None),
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

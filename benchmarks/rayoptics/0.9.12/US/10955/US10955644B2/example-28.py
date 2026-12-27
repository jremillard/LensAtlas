"""US10955644B2/example-28: zoom lens, 28 elements, 189.93 to 490.39 mm, f/5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d19, d22, d24
    1: (189.93, 5.71, 58.72, 52.89, 5.24, 22.95, 2.08),
    2: (305.55, 5.71, 84.9, 26.77, 6.8, 20.29, 3.12),
    3: (490.39, 5.71, 108.78, 2.63, 2.93, 24.71, 2.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.62615e-06, 5.45187e-09, -1.06603e-11, 2.59025e-14),
    14: (0.0, 2.98721e-06, 6.43178e-09, -1.12044e-11, 2.95382e-14),
}  # fmt: skip


def rows(d5, d11, d19, d22, d24):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (145.227, 11.73, (1.48749, 70.23)),  # 1
        (2973.253, 0.2, None),
        (138.335, 3.0, (1.673, 38.26)),
        (75.845, 16.95, (1.43875, 94.66)),
        (985.334, d5, None),  # 5
        (-436.095, 3.94, (1.85478, 24.8)),
        (-74.917, 1.6, (1.48749, 70.23)),
        (49.184, 2.84, (1.8, 29.84)),
        (62.645, 5.78, None),
        (-71.98, 1.5, (1.83481, 42.71)),  # 10
        (194.121, d11, None),
        (0.0, 1.8, None),  # 12: stop
        (70.532, 5.97, (1.497, 81.54)),
        (-111.78, 3.27, None),
        (-638.347, 1.5, (1.84666, 23.78)),  # 15
        (129.89, 6.64, (1.43875, 94.66)),
        (-65.692, 0.2, None),
        (82.485, 16.58, (1.43875, 94.66)),
        (-45.906, d19, None),
        (183.146, 1.1, (1.7725, 49.6)),  # 20
        (25.017, 2.5, (1.85478, 24.8)),
        (36.54, d22, None),
        (71.798, 1.0, (1.58144, 40.75)),
        (26.976, d24, None),
        (30.066, 3.13, (1.43875, 94.66)),  # 25
        (327.127, 1.89, None),
        (205.926, 2.45, (1.85478, 24.8)),
        (-49.304, 0.9, (1.59282, 68.63)),
        (37.671, 2.29, None),
        (-77.012, 0.9, (1.7725, 49.6)),  # 30
        (47.424, 3.19, None),
        (45.955, 5.4, (1.58313, 59.38)),
        (-91.431, 1.95, None),
        (24.803, 1.1, (1.8081, 22.76)),
        (20.7, 4.18, (1.51742, 52.43)),  # 35
        (131.562, 0.3, None),
        (26.918, 2.23, (1.5927, 35.31)),
        (45.737, 1.0, (1.91082, 35.25)),
        (22.854, 2.47, None),
        (60.942, 0.95, (1.883, 40.76)),  # 40
        (15.909, 6.4, (1.72047, 34.71)),
        (-23.982, 0.95, (1.8061, 40.92)),
        (41.874, 1.97, None),
        (37.861, 8.37, (1.65412, 39.68)),
        (-88.792, 1.3, (1.92286, 20.88)),  # 45
        (138.592, 35.09, None),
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
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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

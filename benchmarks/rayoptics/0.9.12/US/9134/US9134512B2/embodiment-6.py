"""US9134512B2/embodiment-6: zoom lens, 18 elements, 16.53 to 237.95 mm, f/3.42 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d19, d22, d29, d32
    1: (16.53, 3.42, 0.96, 30.58, 1.95, 9.85, 0.5, 35.81),
    2: (54.38, 4.72, 31.96, 12.66, 6.83, 4.97, 1.99, 52.23),
    3: (237.95, 5.88, 62.96, 0.99, 10.61, 1.19, 0.97, 64.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 6.30178e-06, 1.50511e-08, -2.05234e-10, 6.44127e-13),
    16: (0.0, 1.05568e-05, 1.21789e-08, -5.6336e-11, 0.0),
    20: (0.0, 5.19379e-06, 5.86158e-09, -4.04284e-10, 2.91147e-12),
    23: (0.0, -2.55268e-05, 1.94963e-08, -1.64421e-11, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d22, d29, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (112.705, 1.25, (1.738, 32.3)),  # 1
        (55.432, 7.64, (1.497, 81.5)),
        (-2753.053, 0.12, None),
        (56.614, 5.02, (1.603, 65.4)),
        (210.789, d5, None),  # 5
        (54.671, 1.2, (1.883, 40.8)),
        (13.657, 6.67, None),
        (-33.734, 1.19, (1.883, 40.8)),
        (35.557, 0.15, None),
        (28.953, 4.58, (1.84666, 23.9)),  # 10
        (-30.521, 0.93, None),
        (-20.391, 1.2, (1.7725, 49.6)),
        (-68.003, d13, None),
        (0.0, 1.0, None),  # 14: stop
        (22.967, 3.31, (1.68893, 31.1)),  # 15
        (-947.226, 0.15, None),
        (37.902, 1.07, (1.80518, 25.4)),
        (13.701, 5.39, (1.51633, 64.1)),
        (-61.032, d19, None),
        (-29.117, 2.66, (1.85026, 32.3)),  # 20
        (-14.23, 1.0, (1.72916, 54.7)),
        (107.497, d22, None),
        (120.621, 3.76, (1.48749, 70.2)),
        (-20.796, 0.0, None),
        (71.956, 4.17, (1.497, 81.5)),  # 25
        (-20.21, 1.2, (1.84666, 23.9)),
        (147.624, 0.32, None),
        (49.357, 4.06, (1.71736, 29.5)),
        (-41.276, d29, None),
        (-247.069, 2.22, (1.92286, 18.9)),  # 30
        (-48.567, 1.19, (1.883, 40.8)),
        (45.614, d32, None),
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

"""US10620399B2/example-4: zoom lens, 22 elements, 20.4 to 118.09 mm, f/3.31 to 3.3. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, d13, d20, d23
    1: (20.4, 3.31, 0.41, 51.15, 10.75),
    2: (59.15, 3.31, 41.66, 8.62, 12.04),
    3: (118.09, 3.3, 57.48, 3.96, 0.88),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    14: (0.0, -7.0268357e-07, -2.8254006e-07, 1.9442811e-07, -1.0869783e-08, -6.5332158e-09, 1.0648429e-09, 8.0520025e-12, -1.2814263e-11, 6.6704958e-13, 5.0970812e-14, -5.3557213e-15, -3.088777e-18, 1.5245419e-17, -4.157572e-19, -1.2158029e-20, 6.9438881e-22, -8.1994339e-24),
}  # fmt: skip


def rows(d13, d20, d23):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (89.55061, 2.53098, (1.772499, 49.6)),  # 1
        (46.20108, 26.48567, None),
        (-170.63384, 2.20059, (1.695602, 59.05)),
        (232.43449, 0.39804, None),
        (72.57068, 4.47015, (1.89286, 20.36)),  # 5
        (106.19898, 9.28374, None),
        (2685.83228, 5.32667, (1.43875, 94.66)),
        (-153.59919, 14.66212, None),
        (113.63731, 2.16853, (1.85478, 24.8)),
        (59.63066, 15.98231, (1.43875, 94.66)),  # 10
        (-90.1278, 0.14311, None),
        (70.15326, 7.22393, (1.695602, 59.05)),
        (661.14022, d13, None),
        (52.60017, 1.38, (1.854, 40.38)),
        (24.43846, 7.35169, None),  # 15
        (-41.94664, 1.0507, (1.592824, 68.62)),
        (37.98271, 4.32904, None),
        (43.08412, 5.54251, (1.592701, 35.31)),
        (-50.53315, 1.0509, (1.592824, 68.62)),
        (-188.16409, d20, None),  # 20
        (-40.22044, 1.05085, (1.63246, 63.77)),
        (45.33398, 3.77263, (1.625882, 35.7)),
        (-236.50416, d23, None),
        (0.0, 1.40031, None),  # 24: stop
        (167.28051, 3.05237, (1.9165, 31.6)),  # 25
        (-82.28668, 0.2001, None),
        (29.42802, 8.35992, (1.496999, 81.54)),
        (-39.92973, 1.11193, (1.910823, 35.25)),
        (109.93898, 5.82991, None),
        (40.35878, 6.58497, (1.749497, 35.28)),  # 30
        (-84.78434, 1.14152, None),
        (135.35453, 1.8001, (1.900433, 37.37)),
        (17.94607, 9.53921, (1.695602, 59.05)),
        (-613.17875, 0.38246, None),
        (30.56287, 6.55776, (1.43875, 94.66)),  # 35
        (-23.83965, 1.99868, (1.953748, 32.32)),
        (25.94805, 19.72576, None),
        (46.63103, 4.99544, (1.720467, 34.71)),
        (-193.04666, 0.0, None),
        (0.0, 2.3, (1.51633, 64.14)),  # 40
        (0.0, 33.97254, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 39, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[38:-1])
    )
print(json.dumps(out))

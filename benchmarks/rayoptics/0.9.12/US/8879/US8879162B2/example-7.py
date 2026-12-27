"""US8879162B2/example-7: zoom lens, 6 elements, 4.86 to 18.61 mm, f/2.96 to 6.65. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.86, 2.96, 10.84, 2.37, 3.84),
    2: (9.27, 4.16, 4.43, 7.67, 3.47),
    3: (18.61, 6.65, 0.72, 17.8, 3.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.88172e-03, -8.26946e-05, 1.6683e-06, -1.3965e-08),
    2: (0.02, 2.22905e-03, 4.46761e-05, -4.28166e-06, 0.0),
    3: (0.0, -3.40638e-04, 0.0, 0.0, 0.0),
    4: (0.0, -9.95014e-04, -2.7605e-05, 1.4764e-06, -2.0923e-08),
    6: (0.37, -2.53287e-03, 3.51677e-05, -3.96905e-05, 0.0),
    7: (0.0, 4.12045e-04, 1.0095e-04, -3.59184e-05, 0.0),
    12: (0.0, 6.34942e-04, -1.39741e-05, 4.07374e-07, -4.92068e-09),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-20.43, 0.91, (1.497, 81.54)),  # 1
        (5.58, 1.6, None),
        (9.604, 1.32, (1.63493, 23.9)),
        (14.0, d4, None),
        (0.0, 0.74, None),  # 5: stop
        (4.213, 1.34, (1.58313, 59.46)),
        (-12.201, 0.1, None),
        (7.099, 1.21, (1.58313, 59.38)),
        (-16.655, 0.4, (1.64769, 33.79)),
        (2.973, d10, None),  # 10
        (-54.836, 1.54, (1.53071, 55.69)),
        (-8.059, d12, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 15
        (0.0, 0.37, None),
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

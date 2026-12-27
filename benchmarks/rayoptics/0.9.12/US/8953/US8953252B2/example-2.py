"""US8953252B2/example-2: zoom lens, 10 elements, 4.55 to 35.65 mm, f/2.65 to 5.46. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d4, d10, d16, d18, d20
    1: (4.55, 2.65, 0.45, 18.68, 2.24, 2.81, 2.74),
    2: (16.94, 4.2, 8.92, 5.94, 4.02, 8.69, 2.0),
    3: (69.79, 6.5, 19.1, 0.54, 4.06, 18.03, 0.63),
    4: (8.43, 3.25, 3.06, 9.9, 3.46, 4.7, 2.47),
    5: (35.65, 5.46, 14.65, 3.1, 4.21, 13.99, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.14602e-06, 1.48986e-08, 5.90757e-10, 0.0),
    4: (0.0, 2.55043e-05, 4.17894e-08, 5.25814e-10, 0.0),
    7: (0.0, 5.06184e-04, 4.68587e-07, 8.51029e-08, 0.0),
    10: (0.0, 2.25234e-04, -8.01083e-07, 0.0, 0.0),
    12: (0.0, -4.07973e-04, 7.55715e-06, -1.35275e-06, 5.42422e-08),
    13: (0.0, 3.31373e-04, 1.07658e-05, -1.59782e-06, 7.28276e-08),
    19: (0.0, 1.30784e-04, 2.57915e-05, 0.0, 0.0),
    20: (0.0, 7.54269e-04, -4.16843e-06, 7.7665e-07, -6.49906e-09),
}  # fmt: skip


def rows(d4, d10, d16, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.41, 0.8, (1.63493, 23.9)),  # 1
        (14.459, 0.1, None),
        (13.681, 3.64, (1.53071, 55.69)),
        (-65.212, d4, None),
        (-84.556, 0.4, (1.83481, 42.71)),  # 5
        (6.379, 3.36, None),
        (-7.908, 0.45, (1.53071, 55.69)),
        (20.528, 0.17, None),
        (13.407, 2.07, (1.63493, 23.9)),
        (-22.785, d10, None),  # 10
        (0.0, 0.66, None),  # 11: stop
        (6.354, 2.08, (1.58313, 59.38)),
        (-24.704, 0.98, None),
        (12.638, 0.74, (1.90366, 31.32)),
        (4.379, 2.68, (1.48749, 70.23)),  # 15
        (-16.23, d16, None),
        (43.686, 0.4, (1.53071, 55.69)),
        (4.437, d18, None),
        (149.868, 2.43, (1.53071, 55.69)),
        (-8.366, d20, None),  # 20
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),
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

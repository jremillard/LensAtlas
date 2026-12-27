"""US8879162B2/example-13: zoom lens, 6 elements, 5.11 to 19.62 mm, f/3.3 to 6.71. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10
    1: (5.11, 3.3, 12.95, 8.22),
    2: (9.75, 4.38, 5.0, 12.17),
    3: (19.62, 6.71, 0.6, 20.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.49485e-04, 2.80163e-05, -8.56328e-07, 1.08692e-08),
    2: (-0.358, -2.13783e-03, 6.24157e-05, -7.24182e-06, 0.0),
    3: (0.0, -1e-03, 0.0, 0.0, 0.0),
    4: (0.0, -6.99283e-04, -7.49884e-05, 1.02604e-05, -4.49273e-07),
    6: (-0.474, 1.26305e-03, -7.10318e-05, 8.29015e-06, 0.0),
    7: (0.0, 2.85991e-03, 2.04558e-04, -4.03691e-05, 0.0),
    8: (0.0, 3.93695e-03, 4.07276e-04, -5.51515e-05, 0.0),
    10: (0.0, 6.87412e-03, 4.78596e-04, 7.71144e-05, 0.0),
    11: (0.0, -1.19853e-03, 3.9045e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-38.547, 0.91, (1.53071, 55.69)),  # 1
        (3.422, 1.5, None),
        (6.24, 1.7, (1.63493, 23.9)),
        (14.0, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (3.373, 1.69, (1.497, 81.54)),
        (-10.068, 0.1, None),
        (-10.093, 1.0, (1.68893, 31.07)),
        (-15.326, 0.8, (1.68893, 31.07)),
        (29.986, d10, None),  # 10
        (-20.0, 0.6, (1.51633, 64.14)),
        (-20.0, 0.8, None),
        (0.0, 0.5, (1.51633, 64.14)),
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

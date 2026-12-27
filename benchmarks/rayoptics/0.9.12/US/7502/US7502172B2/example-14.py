"""US7502172B2/example-14: zoom lens, 9 elements, 6.48 to 24.77 mm, f/3.03 to 6.99. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d2, d11, d13
    1: (6.48, 3.03, 14.54, 2.65, 2.68),
    2: (12.41, 4.32, 5.72, 7.54, 2.48),
    3: (24.77, 6.99, 0.85, 17.12, 1.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-7.418, -2.17928e-05, -2.42677e-05, 3.80713e-07, 3.98078e-10),
    2: (11.889, 3.69338e-04, -4.19483e-05, 5.64048e-07, 3.51294e-09),
    3: (0.337, -9.33621e-04, 3.63258e-05, 0.0, 0.0),
    6: (6.161, 2.00672e-03, 1.31617e-04, 0.0, 0.0),
    13: (-0.776, -8.44178e-04, 3.51523e-05, 6.30475e-07, -2.93577e-08),
    14: (195.474, -6.69998e-03, 3.95455e-04, -6.06401e-06, 0.0),
}  # fmt: skip


def rows(d2, d11, d13):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-11.066, 0.9, (1.49585, 81.29)),  # 1
        (47.944, d2, None),
        (4.456, 0.75, (1.8061, 40.92)),
        (4.735, 0.01, (1.56384, 60.67)),
        (4.735, 1.33, (1.788, 47.37)),  # 5
        (-25.24, 0.1, None),
        (0.0, 0.2, None),  # 7: stop
        (18.892, 0.93, (1.788, 47.37)),
        (34.093, 0.01, (1.56384, 60.67)),
        (34.093, 0.5, (1.80518, 25.42)),  # 10
        (3.34, d11, None),
        (-32.885, 2.45, (1.52542, 55.78)),
        (-6.702, d13, None),
        (-61.572, 1.0, (1.52542, 55.78)),
        (-11.075, 0.13, None),  # 15
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.2, None),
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

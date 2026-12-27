"""US8879162B2/example-15: zoom lens, 7 elements, 5.07 to 19.44 mm, f/3.01 to 6.74. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (5.07, 3.01, 11.54, 2.4, 2.98),
    2: (9.67, 4.3, 5.0, 8.02, 2.22),
    3: (19.44, 6.74, 0.71, 17.58, 2.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.8526e-04, -2.20115e-05, 2.09565e-07, 0.0),
    2: (-0.725, 1.44973e-03, 3.65628e-05, -7.16116e-07, 0.0),
    3: (0.0, -2.87425e-04, 0.0, 0.0, 0.0),
    4: (0.0, -8.85291e-04, -1.59274e-05, 1.8484e-07, 7.29044e-10),
    6: (-0.488, -6.21463e-04, -7.36334e-06, -6.97893e-06, 0.0),
    7: (0.0, 5.11002e-04, -2.01008e-05, -6.5461e-06, 0.0),
    12: (0.0, 1.33262e-03, -2.36264e-05, 5.79195e-07, 1.09061e-08),
    13: (0.0, 2.40459e-04, -5.80855e-05, 1.61734e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-25.103, 0.7, (1.43875, 94.93)),  # 1
        (6.08, 1.63, None),
        (12.224, 1.6, (1.63493, 23.9)),
        (14.339, d4, None),
        (0.0, 0.7, None),  # 5: stop
        (4.637, 1.32, (1.58313, 59.46)),
        (-14.558, 0.1, None),
        (6.868, 1.54, (1.58313, 59.38)),
        (-30.457, 0.4, (1.64769, 33.79)),
        (3.127, d10, None),  # 10
        (-20.0, 1.7, (1.5311, 55.91)),
        (-5.921, d12, None),
        (-20.0, 0.6, (1.5311, 55.91)),
        (-20.0, 0.35, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 15
        (0.0, 0.5, None),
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

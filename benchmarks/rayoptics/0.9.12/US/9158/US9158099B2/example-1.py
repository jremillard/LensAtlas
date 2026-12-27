"""US9158099B2/example-1: zoom lens, 11 elements, 4.55 to 131.12 mm, f/2.87 to 6.7. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d21
    1: (4.55, 2.87, 0.3, 18.77, 3.28, 3.16, 6.17),
    2: (23.21, 4.96, 15.18, 7.44, 8.14, 11.81, 4.34),
    3: (131.12, 6.7, 27.32, 0.54, 8.78, 17.42, 0.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 3.07582e-04, 7.40085e-07, -2.43096e-07, 0.0),
    9: (0.0, 3.13493e-04, -6.29781e-06, 0.0, 0.0),
    13: (0.0, -1.86188e-04, 1.33104e-06, -6.54846e-08, 1.60686e-09),
    14: (0.0, 4.2072e-04, -4.71232e-07, 0.0, 0.0),
    20: (0.0, -4.57271e-04, 0.0, 0.0, 0.0),
    21: (0.0, 2.57842e-05, 2.01462e-06, -3.08194e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.551, 0.8, (1.91082, 35.25)),  # 1
        (22.771, 3.3, (1.497, 81.54)),
        (-313.298, 0.1, None),
        (20.122, 2.42, (1.497, 81.54)),
        (70.096, d5, None),  # 5
        (200.0, 0.3, (1.91082, 35.25)),
        (6.188, 2.85, None),
        (-10.241, 0.4, (1.7432, 49.34)),
        (18.541, 0.1, None),
        (13.845, 1.55, (1.94595, 17.98)),  # 10
        (-54.863, d11, None),
        (0.0, 0.66, None),  # 12: stop
        (7.931, 2.14, (1.58313, 59.38)),
        (-20.215, 1.83, None),
        (439.84, 0.4, (1.91082, 35.25)),  # 15
        (6.873, 2.15, (1.497, 81.54)),
        (-8.668, d17, None),
        (-16.437, 0.5, (1.5311, 55.91)),
        (15.006, d19, None),
        (241.479, 2.15, (1.5311, 55.91)),  # 20
        (-8.401, d21, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),  # 25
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

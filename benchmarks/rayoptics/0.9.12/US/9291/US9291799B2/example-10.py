"""US9291799B2/example-10: zoom lens, 8 elements, 3.4 to 9.68 mm, f/2.37 to 4.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d16
    1: (3.4, 2.37, 6.71, 1.52, 1.87),
    2: (5.73, 3.41, 3.89, 1.1, 5.11),
    3: (9.68, 4.66, 0.75, 1.82, 7.53),
}

ASPHERES = {  # surface: K, A4, A6
    5: (-10.0, -1.6022e-04, 3.31764e-05),
    6: (0.0, -6.22842e-04, 2.77701e-05),
    8: (-1.41, 1.70738e-03, 5.38227e-05),
    9: (5.0, 7.57941e-04, 7.50268e-06),
    14: (3.458, 6.59706e-03, -6.281e-06),
    17: (0.0, 4.69856e-03, 6.69429e-04),
    18: (-5.0, -2.41366e-03, 1.03144e-03),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-68.014, 0.5, (1.72916, 54.68)),  # 1
        (3.612, 1.08, None),
        (0.0, 4.6, (1.883, 40.8)),
        (0.0, 0.18, None),
        (116.222, 0.61, (2.10205, 16.77)),  # 5
        (-52.235, d6, None),
        (0.0, -0.5, None),  # 7: stop
        (4.202, 1.54, (1.58313, 59.38)),
        (-18.78, 0.05, None),
        (3.681, 1.57, (1.497, 81.54)),  # 10
        (-8.996, 0.4, (1.91082, 35.25)),
        (2.675, 0.26, None),
        (3.864, 1.49, (1.53367, 55.82)),
        (-5.133, d14, None),
        (-14.626, 0.4, (1.53367, 55.82)),  # 15
        (4.801, d16, None),
        (-7.442, 1.0, (1.63493, 23.9)),
        (-2.252, 0.05, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.7, None),  # 20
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

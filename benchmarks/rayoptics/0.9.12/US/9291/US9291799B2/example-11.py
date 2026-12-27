"""US9291799B2/example-11: zoom lens, 8 elements, 3.49 to 9.95 mm, f/2.36 to 4.53. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d15, d17
    1: (3.49, 2.36, 6.94, 1.43, 1.63),
    2: (5.85, 3.3, 3.89, 1.16, 4.95),
    3: (9.95, 4.53, 0.75, 2.51, 6.74),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.88, 9.35994e-04, 3.10895e-05, 2.28289e-06),
    8: (-3.521, 3.46267e-03, -1.47971e-05, 0.0),
    9: (3.63, 3.11008e-03, 6.74965e-05, 0.0),
    10: (0.0, 2.22297e-03, -6.71249e-05, 0.0),
    11: (0.0, -1.72406e-03, 4.12793e-05, 0.0),
    12: (0.0, -4.64416e-03, -4.53966e-05, 0.0),
    13: (0.0, 3.71342e-03, 1.58295e-05, 0.0),
    14: (0.0, 1.13143e-02, -2.00133e-05, 0.0),
    15: (-2.075, 7.54284e-03, 2.61835e-05, 0.0),
    19: (-5.0, -1.17158e-03, 9.60978e-06, 0.0),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-176.066, 0.5, (1.72916, 54.68)),  # 1
        (3.728, 1.02, None),
        (0.0, 4.9, (1.883, 40.8)),
        (0.0, 0.1, None),
        (6.817, 0.8, (1.94595, 17.98)),  # 5
        (8.254, d6, None),
        (0.0, -0.5, None),  # 7: stop
        (4.518, 1.31, (1.53367, 55.82)),
        (-19.193, 0.17, None),
        (6.167, 1.66, (1.53367, 55.82)),  # 10
        (-9.026, 0.12, None),
        (104.406, 0.4, (1.63493, 23.9)),
        (3.032, 0.61, None),
        (8.843, 0.56, (1.53367, 55.82)),
        (-29.045, d15, None),  # 15
        (-62.855, 0.4, (1.53367, 55.82)),
        (5.104, d17, None),
        (-24.926, 0.91, (1.63493, 23.9)),
        (-4.361, 0.95, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 20
        (0.0, 0.7, None),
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

"""US8416505B2/example-10: zoom lens, 11 elements, 4.55 to 139.9 mm, f/3.21 to 6.5. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d6, d12, d18, d20, d22
    1: (4.55, 3.21, 0.4, 19.23, 2.63, 1.56, 5.49),
    2: (23.0, 4.79, 18.74, 5.62, 8.97, 3.55, 3.71),
    3: (139.9, 6.5, 33.29, 0.9, 5.46, 16.17, 0.8),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -2.17523e-05, 5.0046e-06, 4.07235e-08),
    10: (0.0, -1.40927e-04, 6.31214e-06, 0.0),
    14: (0.0, -2.52496e-04, 7.20719e-07, 0.0),
    15: (0.0, 3.2535e-04, 2.95802e-06, 0.0),
    21: (0.0, 4.25796e-05, 2.19625e-05, 0.0),
    22: (0.0, 2.76946e-04, 2.02688e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (63.024, 1.2, (1.883, 40.76)),  # 1
        (27.945, 0.99, None),
        (36.559, 3.67, (1.437, 95.1)),
        (-108.511, 0.15, None),
        (22.72, 3.96, (1.497, 81.54)),  # 5
        (-729.394, d6, None),
        (250.0, 0.4, (1.883, 40.76)),
        (8.45, 3.08, None),
        (-10.436, 0.45, (1.854, 40.39)),
        (14.266, 0.25, None),  # 10
        (17.445, 1.91, (1.94595, 17.98)),
        (-30.562, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (6.745, 2.15, (1.55332, 71.68)),
        (-28.931, 1.59, None),  # 15
        (14.189, 0.7, (1.90366, 31.32)),
        (4.643, 2.46, (1.51823, 58.9)),
        (-19.128, d18, None),
        (-35.904, 0.4, (1.59201, 67.02)),
        (7.307, d20, None),  # 20
        (34.21, 2.57, (1.58913, 61.15)),
        (-10.764, d22, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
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

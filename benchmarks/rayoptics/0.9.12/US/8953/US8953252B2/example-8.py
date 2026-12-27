"""US8953252B2/example-8: zoom lens, 8 elements, 4.54 to 20.54 mm, f/3.59 to 6.73. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d4, d10, d15, d17
    1: (4.54, 3.59, 0.3, 10.84, 3.61, 3.99),
    2: (12.45, 5.8, 5.12, 4.34, 12.41, 2.05),
    3: (34.61, 6.73, 15.59, 0.1, 15.28, 3.0),
    4: (7.98, 4.95, 0.82, 6.31, 9.45, 2.43),
    5: (20.54, 6.73, 9.91, 2.5, 15.5, 1.58),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 3.05574e-04, 1.1983e-06, 5.55453e-08),
    10: (0.0, 1.90557e-04, 0.0, 0.0),
    12: (0.0, -2.26619e-03, -2.52093e-04, 0.0),
    15: (0.0, 1.79548e-03, 0.0, 0.0),
    17: (0.0, 4.19312e-04, -8.28651e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.948, 0.7, (1.63493, 23.9)),  # 1
        (11.663, 0.1, None),
        (12.324, 2.6, (1.53071, 55.69)),
        (-138.564, d4, None),
        (178.657, 0.29, (1.788, 47.37)),  # 5
        (5.474, 1.83, None),
        (-8.986, 0.6, (1.53071, 55.69)),
        (5.43, 0.1, None),
        (5.688, 1.67, (1.74, 32)),
        (-84.774, d10, None),  # 10
        (0.0, 0.2, None),  # 11: stop
        (3.38, 1.57, (1.58313, 59.38)),
        (-19.167, 0.1, None),
        (6.08, 0.7, (1.63493, 23.9)),
        (2.639, d15, None),  # 15
        (-72.343, 1.25, (1.53071, 55.69)),
        (-9.547, d17, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 20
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

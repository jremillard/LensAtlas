"""US8804249B2/example-6: zoom lens, 12 elements, 4.4 to 21.12 mm, f/1.44 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d20, d22
    1: (4.4, 1.44, 0.3, 19.47, 2.96, 4.67),
    2: (9.64, 1.92, 5.08, 5.87, 5.84, 7.31),
    3: (21.12, 2.4, 14.86, 1.62, 12.62, 7.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -3.84113e-04, 1.07108e-05, -1.79993e-07, -1.90529e-09),
    7: (0.0, -5.39129e-04, 1.41688e-05, -3.91232e-07, 1.88868e-09),
    11: (0.0, -6.89492e-05, 1.3906e-06, -2.84601e-08, 3.1607e-10),
    12: (0.0, 8.86529e-05, 1.43992e-06, -1.35507e-08, 0.0),
    20: (0.0, 9.99836e-06, -6.11239e-07, 2.19352e-08, 0.0),
    21: (0.0, -5.80993e-05, -2.61814e-07, 1.12095e-09, 0.0),
}  # fmt: skip


def rows(d3, d9, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.293, 0.6, (1.94595, 17.98)),  # 1
        (20.0, 3.54, (1.7725, 49.6)),
        (158.452, d3, None),
        (99.461, 0.4, (1.883, 40.76)),
        (6.737, 4.06, None),  # 5
        (-31.77, 0.4, (1.7432, 49.34)),
        (32.347, 1.79, None),
        (45.949, 1.35, (1.94595, 17.98)),
        (-58.493, d9, None),
        (0.0, 0.1, None),  # 10: stop
        (10.236, 2.13, (1.85135, 40.1)),
        (138.581, 0.1, None),
        (21.486, 0.89, (1.618, 63.33)),
        (31.876, 0.1, None),
        (9.914, 1.18, (1.883, 40.76)),  # 15
        (14.798, 0.4, (1.8081, 22.76)),
        (6.255, 2.28, None),
        (-58.054, 0.4, (1.80518, 25.42)),
        (10.95, 2.5, (1.58313, 59.38)),
        (-12.289, d20, None),  # 20
        (10.01, 2.2, (1.497, 81.54)),
        (70.0, d22, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.5, None),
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

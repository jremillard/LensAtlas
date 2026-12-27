"""US8928993B2/example-6: zoom lens, 10 elements, 5.01 to 24.04 mm, f/1.84 to 2.99. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d17, d19
    1: (5.01, 1.84, 0.3, 20.88, 3.94, 2.86),
    2: (10.97, 2.25, 6.0, 7.38, 5.59, 5.86),
    3: (24.04, 2.99, 13.97, 1.55, 12.72, 7.42),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.15147e-04, -1.00465e-06, -6.50613e-08),
    11: (0.0, 2.98737e-05, 2.46489e-07, -2.74588e-08),
    17: (0.0, -4.17923e-07, 7.01812e-06, -7.78124e-07),
    18: (0.0, -7.09682e-05, 3.90578e-07, -1.0917e-08),
}  # fmt: skip


def rows(d2, d8, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.393, 2.45, (1.497, 81.54)),  # 1
        (-260.106, d2, None),
        (171.127, 0.7, (1.883, 40.76)),
        (7.982, 4.2, None),
        (-23.38, 0.6, (1.883, 40.76)),  # 5
        (53.25, 0.2, None),
        (21.441, 1.6, (1.92286, 18.9)),
        (-120.476, d8, None),
        (0.0, 0.1, None),  # 9: stop
        (8.12, 1.98, (1.7432, 49.34)),  # 10
        (-84.847, 0.1, None),
        (7.946, 1.82, (1.83552, 42.11)),
        (-57.655, 0.4, (1.7857, 25.12)),
        (4.5, 2.14, None),
        (-72.226, 0.4, (1.52923, 58.47)),  # 15
        (11.144, 1.66, (1.497, 81.54)),
        (-44.832, d17, None),
        (9.721, 1.9, (1.52542, 55.78)),
        (70.0, d19, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 20
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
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

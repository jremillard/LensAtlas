"""US8879162B2/example-2: zoom lens, 5 elements, 4.57 to 17.59 mm, f/2.95 to 6.62. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d9, d11
    1: (4.57, 2.95, 10.82, 2.5, 4.09),
    2: (8.73, 4.19, 4.65, 8.24, 3.2),
    3: (17.59, 6.62, 0.75, 17.85, 3.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.43297e-04, -1.63292e-05, 1.04209e-07, 0.0),
    2: (-0.884, 5.69444e-04, 7.10052e-05, -7.41429e-07, 0.0),
    3: (0.0, -1.24294e-03, 0.0, 0.0, 0.0),
    4: (0.0, -1.11565e-03, -2.47496e-05, 9.40826e-07, -3.84417e-08),
    6: (-0.127, -1.22185e-03, -9.42415e-05, 5.18279e-06, 0.0),
    7: (0.0, 3.56516e-03, -3.76966e-04, 3.79448e-05, 0.0),
    9: (0.0, -9.21985e-05, 7.33874e-04, 0.0, 0.0),
    11: (0.0, 8.45238e-04, -1.29767e-05, 1.82787e-07, 1.96786e-09),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-17.69, 0.97, (1.5311, 55.91)),  # 1
        (4.548, 1.53, None),
        (7.2, 1.4, (1.63493, 23.9)),
        (14.0, d4, None),
        (0.0, 0.7, None),  # 5: stop
        (3.485, 1.58, (1.52542, 55.78)),
        (-8.823, 0.1, None),
        (13.204, 1.3, (1.63493, 23.9)),
        (3.229, d9, None),
        (-30.863, 1.6, (1.5311, 55.91)),  # 10
        (-7.43, d11, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.3, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 15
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

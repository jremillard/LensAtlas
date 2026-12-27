"""US8804249B2/example-5: zoom lens, 10 elements, 4.76 to 18.36 mm, f/1.85 to 2.72. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d17, d19
    1: (4.76, 1.85, 0.3, 18.29, 2.6, 4.16),
    2: (9.5, 2.24, 5.38, 6.66, 4.22, 6.15),
    3: (18.36, 2.72, 13.61, 1.0, 7.07, 8.26),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.03129e-04, -2.79476e-06, -9.5195e-08),
    11: (0.0, 2.1225e-04, -4.25624e-06, 0.0),
    17: (0.0, -7.901e-05, 7.01948e-06, 0.0),
    18: (0.0, -1.55276e-04, 1.37635e-06, 8.00882e-09),
}  # fmt: skip


def rows(d2, d8, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.163, 2.3, (1.497, 81.54)),  # 1
        (-131.721, d2, None),
        (156.85, 0.4, (1.883, 40.76)),
        (7.583, 3.7, None),
        (-26.034, 0.4, (1.83481, 42.71)),  # 5
        (62.13, 0.1, None),
        (18.528, 1.65, (1.92286, 18.9)),
        (-692.164, d8, None),
        (0.0, 0.1, None),  # 9: stop
        (7.397, 1.94, (1.7432, 49.29)),  # 10
        (-68.383, 0.1, None),
        (10.119, 1.86, (1.883, 40.76)),
        (-35.413, 0.4, (1.84666, 23.78)),
        (4.965, 1.65, None),
        (-17.359, 0.4, (1.52518, 61.1)),  # 15
        (84.091, 1.04, (1.7432, 49.29)),
        (-14.821, d17, None),
        (10.692, 1.31, (1.52542, 55.78)),
        (43.348, d19, None),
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

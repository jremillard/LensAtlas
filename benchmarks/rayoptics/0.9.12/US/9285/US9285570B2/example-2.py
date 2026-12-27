"""US9285570B2/example-2: zoom lens, 10 elements, 5.03 to 24.2 mm, f/1.84 to 2.89. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d19
    1: (5.03, 1.84, 0.3, 20.95, 3.5, 4.74),
    2: (10.7, 2.23, 5.65, 8.52, 4.77, 7.17),
    3: (24.2, 2.89, 13.14, 1.8, 9.27, 8.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -1.92439e-04, -4.01467e-06, -7.06408e-09),
    12: (0.0, 2.80184e-04, -5.94716e-06, 1.14233e-07),
    17: (0.0, -2.95183e-04, 2.10662e-06, -7.25857e-07),
    18: (0.0, -6.51591e-05, 8.9221e-07, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.27, 0.65, (1.94595, 17.98)),  # 1
        (20.019, 2.64, (1.83481, 42.71)),
        (203.376, d3, None),
        (73.749, 0.4, (1.91082, 35.25)),
        (7.249, 3.99, None),  # 5
        (-21.829, 0.4, (1.83481, 42.71)),
        (32.903, 0.1, None),
        (17.612, 1.8, (1.92286, 18.9)),
        (-89.189, d9, None),
        (0.0, 0.1, None),  # 10: stop
        (7.51, 2.25, (1.7432, 49.34)),
        (-48.545, 0.33, None),
        (14.459, 1.65, (1.83481, 42.71)),
        (-52.242, 0.4, (1.80518, 25.42)),
        (5.37, 1.46, None),  # 15
        (-61.65, 0.98, (1.497, 81.54)),
        (-12.375, d17, None),
        (13.813, 1.6, (1.52542, 55.78)),
        (58.824, d19, None),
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

"""US9285570B2/example-6: zoom lens, 10 elements, 5.03 to 24.2 mm, f/1.85 to 2.83. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d19
    1: (5.03, 1.85, 0.3, 20.36, 3.5, 4.65),
    2: (10.7, 2.23, 5.63, 8.17, 4.82, 7.15),
    3: (24.2, 2.83, 13.59, 1.8, 9.07, 8.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -2.03141e-04, -2.06946e-06, -3.64167e-08),
    12: (0.0, 2.67444e-04, -4.23733e-06, 5.06036e-08),
    17: (0.0, -3.1724e-04, 5.39901e-06, -7.22464e-07),
    18: (0.0, -1.11797e-04, 6.20333e-07, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.332, 0.65, (1.94595, 17.98)),  # 1
        (19.889, 2.75, (1.83481, 42.71)),
        (231.126, d3, None),
        (78.762, 0.4, (1.91082, 35.25)),
        (7.268, 3.77, None),  # 5
        (-22.696, 0.4, (1.83481, 42.71)),
        (36.446, 0.3, None),
        (18.632, 1.65, (1.94595, 17.98)),
        (-144.225, d9, None),
        (0.0, 0.1, None),  # 10: stop
        (8.132, 2.19, (1.7432, 49.34)),
        (-31.189, 0.59, None),
        (17.117, 1.94, (1.91082, 35.25)),
        (-22.696, 0.4, (1.84666, 23.78)),
        (5.835, 1.3, None),  # 15
        (-21.739, 0.88, (1.497, 81.54)),
        (-10.689, d17, None),
        (11.532, 1.5, (1.52542, 55.78)),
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

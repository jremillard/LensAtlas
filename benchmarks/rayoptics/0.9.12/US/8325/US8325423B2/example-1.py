"""US8325423B2/example-1: zoom lens, 11 elements, 6.06 to 18.76 mm, f/1.85 to 2.39. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d19, d21
    1: (6.06, 1.85, 0.3, 21.11, 3.0, 5.17),
    2: (12.72, 2.19, 7.62, 6.5, 6.15, 6.82),
    3: (23.5, 2.54, 16.02, 1.1, 11.72, 6.1),
    4: (8.22, 1.97, 2.82, 13.63, 3.96, 5.94),
    5: (18.76, 2.39, 12.89, 2.44, 8.9, 7.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.82324e-05, -3.16588e-06, 3.95523e-08, -3.06841e-10),
    7: (0.0, -2.34654e-05, -3.4052e-06, 3.18367e-08, -1.86747e-10),
    11: (0.0, -5.09661e-05, -4.13815e-08, -5.03716e-09, 0.0),
    12: (0.0, 1.14214e-04, 8.07123e-08, 0.0, 0.0),
    19: (0.0, -8.26476e-06, 3.14592e-07, -8.73717e-08, 0.0),
    20: (0.0, -2.99323e-05, 2.94977e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.407, 1.0, (1.94595, 17.98)),  # 1
        (24.711, 3.71, (1.816, 46.62)),
        (181.957, d3, None),
        (62.535, 1.0, (1.883, 40.76)),
        (8.539, 4.99, None),  # 5
        (-35.795, 0.8, (1.58313, 59.38)),
        (15.195, 1.4, None),
        (23.234, 2.08, (2.00069, 25.46)),
        (-202.836, d9, None),
        (0.0, 0.5, None),  # 10: stop
        (11.02, 2.44, (1.58313, 59.38)),
        (-53.044, 0.0, None),
        (0.0, 0.1, None),
        (9.183, 2.4, (1.801, 34.97)),
        (17.413, 0.7, (1.80518, 25.42)),  # 15
        (6.265, 1.8, None),
        (-40.899, 0.7, (1.69895, 30.13)),
        (12.775, 2.64, (1.497, 81.61)),
        (-10.249, d19, None),
        (12.126, 2.49, (1.497, 81.54)),  # 20
        (63.255, d21, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 1.01, None),  # 25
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

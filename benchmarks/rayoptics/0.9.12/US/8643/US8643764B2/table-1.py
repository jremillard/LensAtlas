"""US8643764B2/table-1: zoom lens, 11 elements, 6.05 to 23.46 mm, f/1.82 to 2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d20, d22
    1: (6.05, 1.82, 0.3, 21.11, 2.36, 7.37),
    2: (12.7, 2.14, 7.62, 6.5, 5.53, 9.0),
    3: (23.46, 2.43, 16.02, 1.1, 11.09, 8.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.82324e-05, -3.16588e-06, 3.95523e-08, -3.06841e-10),
    7: (0.0, -2.34654e-05, -3.4052e-06, 3.18367e-08, -1.86747e-10),
    11: (0.0, -5.09661e-05, -4.13815e-08, -5.03716e-09, 0.0),
    12: (0.0, 1.14214e-04, 8.07123e-08, 0.0, 0.0),
    18: (0.0, -8.2648e-06, 3.1459e-07, -8.7372e-08, 0.0),
    21: (0.0, -2.99323e-05, 2.94977e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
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
        (-53.044, 0.1, None),
        (9.183, 2.4, (1.801, 34.97)),
        (17.413, 0.7, (1.80518, 25.42)),
        (6.265, 1.8, None),  # 15
        (-40.899, 0.7, (1.69895, 30.13)),
        (12.775, 2.64, (1.497, 81.61)),
        (-10.249, 0.5, None),
        (0.0, 0.1, (1.59, 30)),
        (0.0, d20, None),  # 20
        (12.126, 2.49, (1.497, 81.54)),
        (63.255, d22, None),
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

"""US7639430B2/embodiment-1: zoom lens, 16 elements, 16.48 to 33.95 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d15, d22, d30
    1: (16.48, 2.9, 24.19, 0.8, 11.03, 39.7908),
    2: (25.6, 2.9, 8.31, 7.19, 4.63, 49.9044),
    3: (33.95, 2.9, 1.82, 11.63, 0.2, 60.023),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    1: (0.0, 1.308623e-05, -1.712362e-08, 2.283492e-11, -1.937373e-14, 7.463068e-18),
    4: (0.0, 1.038522e-05, -4.243209e-09, -3.649043e-11, 4.578133e-14, 0.0),
    30: (0.0, 1.048439e-05, 1.548601e-08, 2.614619e-11, 0.0, 0.0),
}


def rows(d8, d15, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (125.694, 2.0, (1.7725, 49.6)),  # 1
        (22.323, 8.46, None),
        (83.965, 1.8, (1.6935, 53.2)),
        (45.445, 4.95, None),
        (-185.919, 1.2, (1.7725, 49.6)),  # 5
        (45.233, 2.67, None),
        (41.692, 3.49, (1.84666, 23.9)),
        (133.102, d8, None),
        (65.389, 1.3, (1.80518, 25.4)),
        (24.732, 7.0, (1.54072, 47.2)),  # 10
        (-77.629, 0.15, None),
        (45.344, 2.32, (1.51633, 64.1)),
        (95.466, 4.34, None),
        (71.584, 3.4, (1.71999, 50.2)),
        (-95.385, d15, None),  # 15
        (0.0, 1.5, None),  # 16: stop
        (-98.572, 1.4, (1.883, 40.8)),
        (156.199, 2.1, None),
        (-42.174, 1.05, (1.72342, 38)),
        (25.07, 6.84, (1.84666, 23.9)),  # 20
        (-115.748, 0.5, None),
        (0.0, d22, None),
        (32.371, 7.53, (1.497, 81.5)),
        (-24.237, 1.2, (1.84666, 23.9)),
        (-37.055, 0.2, None),  # 25
        (134.864, 1.2, (1.834, 37.2)),
        (23.381, 6.06, (1.497, 81.5)),
        (-91.831, 0.15, None),
        (-225.022, 2.5, (1.6935, 53.2)),
        (-141.436, d30, None),  # 30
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))

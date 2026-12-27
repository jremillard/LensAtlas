"""US12248127B2/embodiment-4: zoom lens, 13 elements, 20.6 to 38.798 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d12, d18, d20, d26
    1: (20.6, 2.91, 18.15, 9.826, 2.485, 5.891, 13.0),
    2: (28.299, 2.91, 8.523, 5.577, 2.201, 6.176, 20.613),
    3: (38.798, 2.91, 1.167, 1.656, 3.055, 5.322, 28.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (104.338, 5.87363e-05, -1.68656e-07, 3.92096e-10, -3.8866e-13, -4.35876e-16),
    4: (13.765, 5.19123e-05, -1.79933e-07, 2.67402e-10, -4.97263e-14, -1.78065e-15),
    14: (0.0, -2.43348e-05, 2.46966e-09, 3.49774e-10, -5.56209e-14, 1.7216e-15),
    15: (0.0, 4.73268e-06, 3.11665e-08, 4.83439e-10, -8.48951e-13, 4.25586e-15),
    25: (0.0, -1.6982e-04, 6.54018e-07, -2.52374e-09, 1.04924e-11, -2.16956e-14),
    26: (0.0, -1.36399e-04, 7.60055e-07, -2.54843e-09, 7.67085e-12, -1.15934e-14),
}  # fmt: skip


def rows(d8, d12, d18, d20, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.537, 1.5, (1.83481, 42.72)),  # 1
        (19.564, 6.7, None),
        (248.211, 2.0, (1.53116, 56.04)),
        (69.396, 6.5, None),
        (-77.13, 1.0, (1.497, 81.61)),  # 5
        (36.985, 0.2, None),
        (32.778, 4.8, (1.69895, 30.05)),
        (354.9, d8, None),
        (39.796, 4.0, (1.8042, 46.5)),
        (-102.483, 3.0, None),  # 10
        (-45.84, 1.0, (1.8061, 33.27)),
        (387.849, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (110.503, 3.6, (1.4971, 81.56)),
        (-52.666, 0.2, None),  # 15
        (28.82, 1.0, (1.8, 29.84)),
        (18.687, 9.1, (1.497, 81.61)),
        (-26.236, d18, None),
        (-307.118, 0.8, (1.5168, 64.2)),
        (19.117, d20, None),  # 20
        (32.733, 8.5, (1.497, 81.61)),
        (-20.706, 0.2, None),
        (-44.608, 1.0, (1.48749, 70.44)),
        (48.669, 5.15, None),
        (-50.417, 1.5, (1.6935, 53.2)),  # 25
        (-326.071, d26, None),
        (0.0, 2.5, (1.5168, 64.17)),
        (0.0, 1.0, None),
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

"""US7589910B2/embodiment-1: zoom lens, 11 elements, 5.2 to 15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d7, d17, d19, d21; F/4 is assumed, no result depends on it
    1: (5.2, 4.0, 21.349, 3.669, 4.009, 0.600023),
    2: (8.83, 4.0, 7.868, 7.448, 4.883, 0.600235),
    3: (15.0, 4.0, 1.825, 17.837, 2.771, 0.600069),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -7.05273e-05, 5.04003e-07, -6.78678e-08, 1.47308e-09),
    17: (0.0, 4.43634e-05, 1.20686e-05, -4.69301e-06, 1.28473e-07),
    19: (0.0, 6.54212e-05, -8.10291e-06, 1.9832e-09, -2.19065e-09),
}  # fmt: skip


def rows(d7, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.422, 1.6, (1.7331, 48.89)),  # 1
        (9.225, 4.11, None),
        (-180.153, 1.2, (1.7725, 49.6)),
        (11.584, 4.1, None),
        (20.498, 3.55, (1.801, 34.97)),  # 5
        (-34.36, 1.0, (1.757, 47.82)),
        (232.236, d7, None),
        (0.0, 1.0, None),  # 8: stop
        (8.821, 1.56, (1.7725, 49.6)),
        (22.899, 0.1, None),  # 10
        (7.072, 1.45, (1.8044, 39.59)),
        (11.355, 0.7, (1.801, 34.97)),
        (3.897, 2.25, (1.48749, 70.24)),
        (6.572, 0.33, None),
        (11.142, 0.6, (1.7495, 35.28)),  # 15
        (4.205, 2.13, (1.497, 81.54)),
        (-100.0, d17, None),
        (12.952, 2.5, (1.43875, 94.94)),
        (-153.191, d19, None),
        (0.0, 1.24, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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

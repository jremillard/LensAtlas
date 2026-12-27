"""US8320052B2/example-1: zoom lens, 12 elements, 14.3 to 41.16 mm, f/3.57 to 6.04. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d18, d21
    1: (14.3, 3.57, 30.45, 2.43, 4.23),
    2: (24.21, 4.59, 15.3, 1.74, 20.15),
    3: (41.16, 6.04, 1.0, 14.63, 21.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.538, -7.1e-07, -1.78954e-07, 2.57361e-09, -1.81715e-11, 4.84106e-14),
    10: (-0.208, 2.97944e-05, 2.1246e-07, 1.03585e-09, 5.07425e-11, 0.0),
    17: (-2.601, -3.24893e-05, -8.37425e-07, -3.47475e-08, 6.59903e-12, 0.0),
    18: (9.138, 5.12618e-05, 2.35069e-07, -3.1087e-08, 2.70639e-10, 0.0),
    21: (0.0, 6.27939e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d18, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.314, 1.85, (1.7725, 49.6)),  # 1
        (22.006, 3.47, None),
        (95.404, 2.0, (1.58313, 59.38)),
        (14.459, 8.64, None),
        (27.266, 2.5, (1.84666, 23.78)),  # 5
        (49.21, d6, None),
        (55.298, 4.58, (1.883, 40.76)),
        (-61.934, 1.6, None),
        (0.0, 0.9, None),  # 9: stop
        (11.837, 4.0, (1.497, 81.54)),  # 10
        (-133.102, 1.0, (1.91082, 35.25)),
        (20.401, 3.57, None),
        (-120.123, 1.0, (1.5927, 35.31)),
        (14.62, 0.4, None),
        (10.841, 4.0, (1.51742, 52.43)),  # 15
        (14.806, 0.58, None),
        (14.11, 5.66, (1.497, 81.61)),
        (-55.308, d18, None),
        (159.991, 1.0, (1.834, 37.16)),
        (24.088, 0.8, (1.63387, 23.38)),  # 20
        (47.331, d21, None),
        (-199.505, 2.9, (1.7859, 44.2)),
        (-37.085, 10.0, None),
        (0.0, 4.8, (1.51633, 64.14)),
        (0.0, 1.6, None),  # 25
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

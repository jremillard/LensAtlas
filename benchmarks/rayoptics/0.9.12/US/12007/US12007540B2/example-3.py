"""US12007540B2/example-3: zoom lens, 17 elements, 72.16 to 291.506 mm, f/4.12 to 5.78. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d5, d13, d19, d22, d27
    1: (72.16, 4.12, 2.0, 16.662, 15.339, 2.345, 3.932),
    2: (127.955, 4.98, 26.468, 7.543, 8.629, 9.055, 15.801),
    3: (291.506, 5.78, 68.605, 1.871, 16.096, 1.588, 33.218),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    14: (0.0, -9.6452955e-06, 6.8850472e-07, -3.1230718e-08, -7.3584215e-09, 5.7249775e-10, 1.354122e-11, -2.2228224e-12),
    15: (0.0, 3.8685591e-06, 7.2484683e-07, -5.489728e-08, -4.1143453e-09, 4.7730917e-10, 4.0642451e-12, -1.6974458e-12),
}  # fmt: skip


def rows(d5, d13, d19, d22, d27):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (205.96933, 2.0, (1.834, 37.21)),  # 1
        (95.90276, 6.186, (1.4139, 100.82)),
        (-296.91414, 0.15, None),
        (84.46077, 5.239, (1.48749, 70.44)),
        (1465.72203, d5, None),  # 5
        (82.14405, 1.0, (1.72916, 54.68)),
        (41.51553, 4.802, (1.51633, 64.14)),
        (-124.10702, 3.141, None),
        (-434.49905, 1.01, (1.804, 46.53)),
        (17.30147, 4.21, (1.85896, 22.73)),  # 10
        (38.27414, 5.521, None),
        (-32.13566, 1.0, (1.883, 40.76)),
        (-362.93028, d13, None),
        (38.56554, 4.867, (1.58313, 59.38)),
        (-119.50546, 0.15, None),  # 15
        (43.94432, 1.0, (1.85896, 22.73)),
        (27.23918, 7.01, (1.497, 81.54)),
        (-38.62218, 2.0, None),
        (0.0, d19, None),  # 19: stop
        (30.18637, 1.0, (1.883, 40.76)),  # 20
        (18.57061, 4.286, (1.60738, 56.82)),
        (153.81266, d22, None),
        (66.8017, 1.0, (1.83481, 42.74)),
        (14.43231, 2.038, None),
        (164.75287, 1.01, (1.51633, 64.14)),  # 25
        (11.80971, 2.847, (1.6398, 34.47)),
        (50.56833, d27, None),
        (-64.52682, 2.765, (1.58144, 40.75)),
        (-31.51979, 31.75, None),
        (0.0, 2.85, (1.54763, 54.99)),  # 30
        (0.0, 1.145, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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

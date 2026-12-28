"""US7411741B2/example-1: zoom lens, 10 elements, 5.06 to 17.4 mm, f/3.57 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d11, d12, d19, d21
    1: (5.06, 3.57, 0.5, 5.96, 8.05, 3, 3.5),
    2: (9.39, 4.48, 3.94, 2.51, 5.47, 5.26, 3.82),
    3: (17.4, 5.1, 6.36, 0.1, 1.9, 9.15, 3.5),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (0.0, -9.62954e-05, -9.91838e-07, 4.4403e-09, -1.56989e-10),
    5: (0.0, -8.95438e-05, 5.36299e-07, -4.29158e-08, 1.58586e-09),
    6: (0.0, 6.15799e-05, 1.51272e-06, -7.64944e-08, 2.20503e-09),
    13: (0.0, 7.75773e-05, -4.26074e-06, 1.19693e-06, -1.19729e-08),
    14: (0.0, 0.00063934, 8.68992e-08, 1.27478e-06, 0.0),
    20: (0.0, -0.000291158, 0.0, 0.0, 0.0),
    21: (0.0, -0.000522271, 4.57457e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d12, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.5, 0.8, (2.0017, 20.6)),  # 1
        (9.307, 2.82, None),
        (0.0, 9.0, (1.834, 37.16)),
        (0.0, 0.2, None),
        (12.58, 2.91, (1.713, 53.87)),  # 5
        (-16.892, d6, None),
        (-21.881, 0.7, (1.883, 40.76)),
        (15.332, 1.15, None),
        (-12.701, 0.7, (1.883, 40.76)),
        (14.117, 1.8, (1.92286, 20.88)),  # 10
        (-22.374, d11, None),
        (0.0, d12, None),  # 12: stop
        (8.306, 2.21, (1.60562, 43.72)),
        (-47.108, 0.2, None),
        (12.266, 2.94, (1.497, 81.54)),  # 15
        (-14.421, 0.1, None),
        (14.842, 2.14, (1.48749, 70.23)),
        (-17.807, 0.82, (1.92286, 20.88)),
        (4.864, d19, None),
        (9.403, 2.0, (1.497, 81.54)),  # 20
        (-87.995, d21, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.39, None),  # 25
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))

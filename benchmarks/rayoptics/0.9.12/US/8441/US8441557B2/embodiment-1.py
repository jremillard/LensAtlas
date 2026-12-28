"""US8441557B2/embodiment-1: zoom lens, 13 elements, 2.341 to 63.214 mm, f/1.89 to 3.48. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d7, d12, d15, d19
    1: (2.341, 1.89, 0.798, 21.679, 6.918, 2.233),
    2: (12.186, 2.49, 14.772, 7.705, 3.945, 5.207),
    3: (63.214, 3.48, 21.577, 0.9, 6.864, 2.288),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -2.12e-04, 1.3e-05, 1.49e-06, -5.03e-08),
    9: (0.0, -5.14e-04, 1.88e-05, -1.64e-06, 6.86e-07),
    14: (0.0, -2.73e-04, -1.68e-06, 4.7e-07, 0.0),
    15: (0.0, -2.46e-04, 2.12e-06, 4.23e-07, 0.0),
    16: (0.0, -2.74e-04, 1.07e-06, 2.22e-08, 0.0),
    20: (0.0, -1.57e-03, 3.77e-04, -4.15e-05, 1.43e-06),
    21: (0.0, -1.91e-03, 3.04e-04, -2e-05, -6.65e-07),
    22: (0.0, 8.88e-04, -2.45e-04, 5.16e-05, -3.41e-06),
    23: (0.0, 3.62e-03, -4.79e-04, 1.05e-04, -8e-06),
}  # fmt: skip


def rows(d7, d12, d15, d19):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-73.721, 1.5, (1.847, 23.78)),  # 1
        (54.25, 4.2, (1.593, 68.62)),
        (-46.112, 0.15, None),
        (60.955, 2.026, (1.697, 55.46)),
        (-165.279, 0.15, None),  # 5
        (22.622, 1.889, (1.883, 40.81)),
        (47.743, d7, None),
        (240.423, 0.6, (1.851, 40.1)),
        (5.713, 1.751, None),
        (-6.612, 0.4, (1.883, 40.81)),  # 10
        (9.38, 1.4, (1.946, 17.98)),
        (-23.5, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (19.409, 2.3, (1.583, 59.46)),
        (-28.154, d15, None),  # 15
        (11.806, 1.9, (1.821, 42.71)),
        (0.0, 1.0, (1.923, 20.88)),
        (9.845, 1.812, (1.639, 55.45)),
        (-12.477, d19, None),
        (172.006, 0.6, (1.623, 58.2)),  # 20
        (5.454, 2.87, None),
        (6.543, 2.7, (1.497, 81.56)),
        (-12.975, 1.498, None),
        (0.0, 0.3, (1.517, 64.2)),
        (0.0, 0.25, None),  # 25
        (0.0, 0.5, (1.517, 64.2)),
        (0.0, 0.53, None),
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

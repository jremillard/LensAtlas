"""US8325423B2/example-8: zoom lens, 11 elements, 6.07 to 18.78 mm, f/1.85 to 2.43. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d19, d21
    1: (6.07, 1.85, 0.63, 21.1, 4.58, 3.51),
    2: (12.74, 2.18, 7.89, 6.33, 7.19, 5.51),
    3: (23.52, 2.61, 15.9, 1.39, 13.55, 4.26),
    4: (8.22, 1.96, 3.36, 13.62, 5.18, 4.47),
    5: (18.78, 2.43, 12.57, 2.26, 10.42, 5.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.4723e-04, 1.02657e-05, -1.5372e-07, 7.29943e-10),
    7: (0.0, -6.03831e-04, 1.14883e-05, -2.01411e-07, 1.19791e-09),
    11: (0.0, -1.43577e-05, -5.53403e-07, -8.85897e-09, 0.0),
    12: (0.0, 8.95102e-05, -1.03207e-06, 0.0, 0.0),
    19: (0.0, 8.70021e-05, 3.84489e-07, -1.40489e-08, 0.0),
    20: (0.0, -2.65103e-06, 1.62547e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.65, 1.0, (1.94595, 17.98)),  # 1
        (25.397, 3.62, (1.816, 46.62)),
        (179.536, d3, None),
        (69.45, 1.0, (1.883, 40.76)),
        (8.584, 3.91, None),  # 5
        (151.215, 0.8, (1.58313, 59.38)),
        (13.194, 2.66, None),
        (25.436, 1.65, (1.92286, 20.88)),
        (272.152, d9, None),
        (0.0, 0.5, None),  # 10: stop
        (13.592, 2.27, (1.7432, 49.34)),
        (-48.258, 0.0, None),
        (0.0, 0.1, None),
        (6.86, 2.68, (1.497, 81.54)),
        (17.551, 0.59, (1.7552, 27.51)),  # 15
        (5.593, 1.95, None),
        (-20.066, 0.6, (1.92286, 20.88)),
        (-80.822, 2.0, (1.58313, 59.38)),
        (-10.406, d19, None),
        (11.944, 2.62, (1.497, 81.54)),  # 20
        (84.174, d21, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 1.02, None),  # 25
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

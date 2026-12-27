"""US9086562B2/example-5: zoom lens, 14 elements, 28.84 to 72.75 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d3, d12, d22, d25, d27
    1: (28.84, 4.12, 1.0, 15.119, 8.134, 7.994, 25.0),
    2: (45.5, 4.12, 14.72, 6.859, 7.985, 8.143, 32.512),
    3: (72.75, 4.12, 26.574, 1.5, 2.0, 14.128, 46.265),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 5.0726e-06, -2.0642e-08, 7.2432e-12, -7.7243e-14),
    11: (0.0, 1.2448e-05, 6.2641e-08, -4.1464e-10, 3.7288e-12),
    13: (0.0, -2.0141e-05, -7.4148e-08, 1.9449e-09, -1.8742e-11),
    14: (0.0, -1.65e-05, -4.6958e-08, 1.5115e-09, -1.5571e-11),
    21: (0.0, -3.5243e-05, 9.4732e-08, -4.4411e-10, 9.3763e-13),
    22: (0.0, 1.2332e-05, 1.1967e-08, 1.2937e-10, -5.5967e-13),
    25: (0.0, -2.2276e-06, 2.1247e-08, 3.0216e-11, -2.0737e-13),
}  # fmt: skip


def rows(d3, d12, d22, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.504, 1.8, (1.85505, 23.78)),  # 1
        (35.768, 10.116, (1.59489, 68.62)),
        (189.942, d3, None),
        (49.6, 0.08, (1.5529, 45)),
        (46.448, 1.2, (1.7469, 49.22)),  # 5
        (12.397, 7.119, None),
        (3632.76, 0.9, (1.80932, 39.64)),
        (54.713, 0.5, None),
        (29.575, 3.329, (1.85505, 23.78)),
        (-118.037, 0.832, None),  # 10
        (-37.064, 0.9, (1.81081, 40.73)),
        (801.926, d12, None),
        (153.826, 2.38, (1.59412, 67.02)),
        (-38.249, 2.5, None),
        (0.0, 1.5, None),  # 15: stop
        (16.616, 3.246, (1.59489, 68.62)),
        (21.658, 3.805, None),
        (-38.974, 0.8, (1.91048, 31.31)),
        (23.944, 2.151, (1.56605, 60.83)),
        (89.973, 0.977, None),  # 20
        (30.267, 5.318, (1.6998, 55.46)),
        (-20.005, d22, None),
        (73.702, 1.5, (1.65222, 33.84)),
        (85.267, 1.0, (1.55516, 71.68)),
        (30.348, d25, None),  # 25
        (0.0, 0.8, (1.51872, 64.2)),
        (0.0, d27, None),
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

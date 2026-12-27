"""US9013805B2/example-2: zoom lens, 18 elements, 18.389 to 266.637 mm, f/3.55 to 6.54. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d23, d32, d34
    1: (18.389, 3.55, 0.998, 42.972, 12.914, 35.504, 1.999896),
    2: (70.022, 5.23, 34.11, 19.05, 6.664, 67.161, 1.99831),
    3: (266.637, 6.54, 59.405, 3.466, 3.497, 86.723, 2.002957),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    8: (0.857006, 0.0, 1.862035e-06, 0.0, -8.958135e-09, 0.0, 1.069766e-11, 0.0, -6.079472e-14),
    20: (0.0, -6.555079e-06, 1.091544e-05, -6.02549e-07, 3.010946e-08, 2.751633e-09, -7.644851e-11, -1.79405e-11, 4.87931e-13),
    24: (0.0, 2.230991e-05, -1.771366e-05, -3.12401e-07, 1.878334e-07, -2.500081e-08, 1.242218e-09, -2.42885e-13, -1.370921e-12),
    25: (0.0, 1.183722e-05, 7.204801e-07, 1.815666e-08, -2.830274e-10, -7.460904e-11, -6.165028e-12, -3.144574e-13, -1.25531e-15),
    31: (0.0, -9.73428e-06, -1.813133e-07, -3.162142e-07, -4.144355e-09, 2.596691e-09, 7.534217e-11, -2.607195e-11, 1.079595e-12),
}  # fmt: skip


def rows(d5, d13, d23, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.6564, 1.65, (1.84661, 23.9)),  # 1
        (61.3412, 9.644, (1.497, 81.5)),
        (-2816.266, 0.2, None),
        (67.497, 5.291, (1.618, 63.3)),
        (175.7026, d5, None),  # 5
        (149.2302, 1.25, (1.883, 40.8)),
        (17.9448, 8.266, None),
        (-54.9413, 0.2, (1.52771, 41.8)),
        (-52.9053, 1.0, (1.804, 46.6)),
        (63.107, 0.749, None),  # 10
        (36.134, 5.93, (1.80809, 22.8)),
        (-38.7242, 1.0, (1.83481, 42.7)),
        (103.9635, d13, None),
        (0.0, 1.0, None),  # 14: stop
        (34.5752, 3.506, (1.6134, 44.3)),  # 15
        (-53.3817, 0.245, None),
        (28.5211, 5.05, (1.497, 81.5)),
        (-31.9623, 1.0, (1.90366, 31.3)),
        (195.2348, 2.71, None),
        (-63.0006, 1.5, (1.80348, 40.4)),  # 20
        (24.433, 0.956, None),
        (26.917, 2.498, (1.84661, 23.9)),
        (62.8543, d23, None),
        (48.9113, 4.374, (1.5156, 63.1)),
        (-43.5856, 0.523, None),  # 25
        (43.4326, 0.9, (1.92286, 20.9)),
        (23.2535, 6.01, (1.51742, 52.4)),
        (-50.3967, 1.888, None),
        (-225.5485, 2.889, (1.84661, 23.9)),
        (-34.9184, 0.184, None),  # 30
        (-38.836, 1.5, (1.80348, 40.4)),
        (52.263, d32, None),
        (0.0, 3.7, (1.5168, 64.2)),
        (0.0, d34, None),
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

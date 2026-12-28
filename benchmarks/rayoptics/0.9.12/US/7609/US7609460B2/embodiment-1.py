"""US7609460B2/embodiment-1: zoom lens, 15 elements, 1 to 13.813 mm, f/1.85 to 2.62. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d13, d17, d32
    1: (1, 1.853, 0.263, 6.132, 1.668, 0.333, 0.245),
    2: (3.757, 2.357, 3.845, 2.55, 0.762, 1.239, 0.245),
    3: (13.813, 2.615, 5.96, 0.436, 0.99, 1.01, 0.245),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    12: (0.0, -0.00517258, -0.000274903, 0.0, 0.0),
    13: (0.0, -0.00138509, 0.000736818, -0.000217753, 0.0),
    14: (0.0, -0.0072988, 0.00209368, -0.00191226, 0.000731208),
    22: (2.754614, -0.0116739, -0.00115376, -0.000121967, 0.0),
}  # fmt: skip


def rows(d5, d10, d13, d17, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.0283, 0.253609, (1.84666, 23.8)),  # 1
        (7.12366, 0.948169, (1.6968, 55.5)),
        (-40.8605, 0.015134, None),
        (7.01928, 0.609747, (1.83481, 42.7)),
        (23.73248, d5, None),  # 5
        (22.75719, 0.122084, (1.83481, 42.7)),
        (2.14641, 0.493531, None),
        (-2.39061, 0.125971, (1.83481, 42.7)),
        (2.39061, 0.508593, (1.92286, 20.9)),
        (-19.82495, d10, None),  # 10
        (0.0, 0.345177, None),  # 11: stop
        (4.46842, 0.74345, (1.58313, 59.5)),
        (-7.94988, d13, None),
        (5.03448, 0.38507, (1.6935, 53.2)),
        (-18.87926, 0.136065, (1.94595, 18)),  # 15
        (13.16641, 0.355275, (1.62041, 60.3)),
        (-4.9662, d17, None),
        (21.88344, 0.136536, (1.8042, 46.5)),
        (2.33565, 0.348071, None),
        (-8.59731, 0.121068, (1.6968, 55.5)),  # 20
        (7.44592, 0.87959, None),
        (3.88622, 0.724055, (1.80139, 45.5)),
        (-3.52609, 0.151713, (1.94595, 18)),
        (-7.2514, 0.458857, None),
        (8.54931, 0.387483, (1.7725, 49.6)),  # 25
        (-8.54931, 0.303048, None),
        (0.0, 0.130148, (1.5168, 64.2)),
        (0.0, 0.817808, None),
        (0.0, 0.230029, (1.55232, 63.4)),
        (0.0, 0.211869, None),  # 30
        (0.0, 0.151335, (1.5168, 64.2)),
        (0.0, d32, None),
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

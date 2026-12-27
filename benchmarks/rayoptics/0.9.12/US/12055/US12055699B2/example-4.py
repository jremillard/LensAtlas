"""US12055699B2/example-4: zoom lens, 17 elements, 72.087 to 291.231 mm, f/4.12 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d18, d23, d28
    1: (72.087, 4.12, 1.018, 18.532, 7.648, 12.847, 3.361),
    2: (144.174, 4.65, 41.596, 9.309, 10.071, 11.439, 11.545),
    3: (291.231, 5.77, 72.481, 1.726, 18.476, 2.292, 19.862),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    14: (0.0, -1.669388e-06, -8.3412472e-07, 2.1943876e-07, -3.389993e-08, 2.4176128e-09, -2.4787767e-11, -5.2428815e-12),
    15: (0.0, 7.7614047e-06, -9.5064558e-07, 2.4003477e-07, -3.7251968e-08, 3.2647523e-09, -1.2773873e-10, -1.3309567e-12),
}  # fmt: skip


def rows(d5, d12, d18, d23, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (254.07527, 2.0, (1.8061, 33.27)),  # 1
        (100.16956, 6.274, (1.48749, 70.42)),
        (-270.04988, 0.1, None),
        (83.92452, 4.568, (1.497, 81.59)),
        (394.41685, d5, None),  # 5
        (183.49891, 2.446, (1.48749, 70.42)),
        (-183.53469, 13.227, None),
        (0.0, 1.011, (1.83481, 42.74)),
        (17.99368, 3.25, (1.89286, 20.36)),
        (37.83196, 2.965, None),  # 10
        (-31.07695, 1.0, (1.95375, 32.32)),
        (-72.72799, d12, None),
        (0.0, 0.75, None),  # 13: stop
        (20.19515, 3.89, (1.58313, 59.38)),
        (80.22129, 7.855, None),  # 15
        (36.93867, 1.0, (1.883, 39.22)),
        (14.36717, 5.074, (1.497, 81.59)),
        (-250.6947, d18, None),
        (134.07652, 2.386, (1.788, 47.37)),
        (-49.43463, 0.857, None),  # 20
        (-23.56084, 1.135, (1.6398, 34.47)),
        (23.56084, 3.75, (1.8707, 40.73)),
        (-45.52795, d23, None),
        (58.98198, 1.0, (1.741, 52.64)),
        (18.33857, 1.453, None),  # 25
        (144.88405, 3.857, (1.64769, 33.79)),
        (-14.74163, 1.0, (1.788, 47.37)),
        (175.58333, d28, None),
        (-33.66681, 2.601, (1.8061, 33.27)),
        (-24.66375, 26.221, None),  # 30
        (0.0, 2.85, (1.54763, 54.98)),
        (0.0, 1.127, None),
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

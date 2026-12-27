"""US10061106B2/example-19: zoom lens, 17 elements, 12.36 to 97.99 mm, f/4.08 to 4.07. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26
    1: (12.36, 4.08, 0.78, 37.63, 2.55, 4.35),
    2: (34.63, 4.08, 25.0, 13.67, 10.27, 12.39),
    3: (97.99, 4.07, 54.27, 1.3, 19.82, 12.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.04869e-05, 1.54782e-07, -5.55781e-10, 8.46666e-13, 0.0),
    7: (0.0, -3.52903e-05, 8.36972e-08, -3.35235e-10, 6.98324e-12, -4.01323e-14),
    14: (0.0, -1.13226e-05, -1.21642e-08, -2.28856e-10, 9.52724e-13, 0.0),
    15: (0.0, 9.93458e-06, -3.15931e-08, -6.14539e-12, 0.0, 0.0),
    23: (0.0, 8.35105e-06, -5.28477e-09, 8.37223e-12, 0.0, 0.0),
    29: (0.0, 4.41962e-06, -6.03687e-08, 1.88526e-10, -6.28225e-13, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (94.396, 2.5, (1.85478, 24.8)),  # 1
        (68.283, 7.1, (1.497, 81.54)),
        (-13762.746, 0.15, None),
        (61.694, 4.92, (1.497, 81.54)),
        (169.527, d5, None),  # 5
        (255.318, 1.65, (1.88227, 37.18)),
        (14.243, 7.5, None),
        (-21.189, 1.0, (1.59282, 68.63)),
        (35.053, 4.47, (2.05023, 27)),
        (-36.266, 1.1, None),  # 10
        (-21.767, 1.2, (1.83481, 42.71)),
        (-56.277, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (23.219, 4.51, (1.58253, 59.32)),
        (-660.457, 4.17, None),  # 15
        (65.382, 3.44, (1.497, 81.54)),
        (-53.694, 0.45, None),
        (54.655, 1.0, (1.91082, 35.25)),
        (15.446, 3.97, (1.497, 81.54)),
        (69.236, 1.2, None),  # 20
        (25.201, 0.8, (1.85478, 24.8)),
        (18.092, 4.84, (1.58253, 59.32)),
        (-70.149, d23, None),
        (213.86, 0.9, (1.83481, 42.71)),
        (11.484, 3.1, (1.8081, 22.76)),  # 25
        (18.898, d26, None),
        (30.229, 1.2, (2.001, 29.13)),
        (20.202, 9.62, (1.51593, 64.25)),
        (-30.26, 12.69, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 30
        (0.0, 0.8, None),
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

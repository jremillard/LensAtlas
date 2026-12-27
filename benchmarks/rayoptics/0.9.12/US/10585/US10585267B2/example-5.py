"""US10585267B2/example-5: zoom lens, 16 elements, 11.58 to 95.132 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d11, d13, d14, d25, d28, d30
    1: (11.58, 4.08, 0.5, 3.942, 25.691, 10.44, 0.9, 10.254, 14.367),
    2: (32.725, 4.08, 21.979, 5.068, 9.836, 5.923, 6.604, 21.047, 14.411),
    3: (95.132, 4.08, 46.887, 6.189, 2.3, 1.3, 15.875, 21.176, 17.946),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, -1.3991e-05, 3.8239e-08, 2.2328e-10, -1.3715e-12, 2.2275e-15, 0.0),
    7: (0.0, -5.3e-05, -7.6151e-08, -4.3e-09, 3.9e-11, -2e-13, -2.3e-16),
    12: (0.0, 4e-06, 5.8421e-08, 4.504e-10, -8.539e-12, 7.3311e-14, 0.0),
    13: (0.0, -5.2901e-06, 6.4645e-08, -1.5013e-10, -1.14e-12, 1.4986e-14, 0.0),
    15: (0.0, -2.25e-05, -1.3704e-08, -4.5201e-11, 4.7189e-13, 0.0, 0.0),
    16: (0.0, 1.745e-05, -1.1115e-08, 1.4387e-10, 2.9982e-13, 0.0, 0.0),
    24: (0.0, -2.01e-05, -8.1402e-08, 4.2887e-10, 1.4548e-12, 0.0, 0.0),
    25: (0.0, 8.0925e-06, -6.3924e-08, 3.7849e-10, -3.3369e-13, 0.0, 0.0),
    29: (0.0, 1.1854e-05, -5.7659e-08, 3.6428e-10, -2.0204e-12, 0.0, 0.0),
    30: (0.0, 2.205e-05, -1.3032e-07, 6.2324e-10, -2.5146e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d14, d25, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.887, 1.8, (1.90366, 31.31)),  # 1
        (46.835, 7.665, (1.53775, 74.7)),
        (170.0, 0.15, None),
        (53.412, 6.302, (1.53775, 74.7)),
        (250.0, d5, None),  # 5
        (194.172, 1.2, (1.85135, 40.1)),
        (12.0, 7.508, None),
        (-31.798, 1.585, (1.618, 63.4)),
        (132.13, 0.15, None),
        (47.083, 4.426, (1.85478, 24.8)),  # 10
        (-37.962, d11, None),
        (-18.679, 0.9, (1.53775, 74.7)),
        (-235.768, d13, None),
        (0.0, d14, None),  # 14: stop
        (18.735, 5.906, (1.59201, 67.02)),  # 15
        (-65.634, 0.15, None),
        (38.267, 4.24, (1.53775, 74.7)),
        (-63.533, 0.15, None),
        (125.295, 0.817, (1.883, 40.76)),
        (12.535, 3.696, (1.53775, 74.7)),  # 20
        (26.385, 0.9, None),
        (19.634, 0.9, (1.8081, 22.76)),
        (15.292, 0.1, None),
        (15.017, 5.27, (1.48749, 70.23)),
        (-35.484, d25, None),  # 25
        (246.107, 0.8, (1.883, 40.76)),
        (11.987, 2.143, (1.89286, 20.36)),
        (17.648, d28, None),
        (42.587, 6.111, (1.497, 81.61)),
        (-34.971, d30, None),  # 30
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))

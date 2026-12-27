"""US8441557B2/embodiment-4: zoom lens, 14 elements, 2.327 to 63.507 mm, f/1.89 to 3.51. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d7, d14, d17, d21
    1: (2.327, 1.89, 0.781, 20.382, 5.918, 2.102),
    2: (12.165, 2.46, 13.974, 7.188, 2.742, 5.278),
    3: (63.507, 3.51, 20.363, 0.8, 5.911, 2.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 4.94e-04, -1.41e-04, 1.38e-05, -3.94e-07),
    9: (0.0, 9.96e-04, -1.75e-04, -5.87e-06, 2.66e-06),
    13: (0.0, 1.28e-03, -4.28e-04, 1.11e-05, 1.1e-06),
    14: (0.0, 7.96e-04, -4.09e-04, 1.49e-05, 7.23e-07),
    16: (0.0, 5.3e-06, -1.88e-05, 6.3e-07, 0.0),
    17: (0.0, 9.46e-05, -1.72e-05, 6.47e-07, 0.0),
    18: (0.0, -3.59e-04, -6.01e-06, 1.75e-07, 0.0),
    23: (0.0, -2.7e-04, -1.68e-04, 2.96e-05, -1.92e-06),
    24: (0.0, -1.56e-04, -3.93e-06, 6.18e-06, 5.43e-07),
    25: (0.0, 3.1e-03, 1.51e-04, -3.1e-05, 4.49e-06),
}  # fmt: skip


def rows(d7, d14, d17, d21):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-86.548, 0.9, (1.847, 23.78)),  # 1
        (47.982, 3.537, (1.593, 68.62)),
        (-52.448, 0.15, None),
        (51.14, 2.191, (1.697, 55.46)),
        (-163.012, 0.15, None),  # 5
        (21.502, 1.83, (1.883, 40.81)),
        (43.246, d7, None),
        (91.662, 0.6, (1.806, 40.73)),
        (4.794, 1.821, None),
        (-7.092, 0.4, (1.883, 40.81)),  # 10
        (9.573, 1.473, (1.946, 17.98)),
        (-20.387, 0.15, None),
        (18.058, 0.6, (1.806, 40.73)),
        (14.567, d14, None),
        (0.0, 1.1, None),  # 15: stop
        (14.084, 2.066, (1.583, 59.46)),
        (-26.234, d17, None),
        (10.715, 1.299, (1.694, 53.2)),
        (0.0, 0.45, (1.923, 20.88)),
        (13.53, 1.704, (1.497, 81.61)),  # 20
        (-10.069, d21, None),
        (-27.754, 1.5, (1.729, 54.04)),
        (5.993, 2.336, None),
        (5.131, 2.8, (1.497, 81.56)),
        (-8.011, 1.2, None),  # 25
        (0.0, 1.01, (1.552, 63.42)),
        (0.0, 0.25, None),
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

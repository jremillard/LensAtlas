"""US8824062B2/example-2: zoom lens, 20 elements, 8 to 138.38 mm, f/1.85 to 2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d8, d17, d20
    1: (8.0, 1.85, 0.75, 42.71, 10.0),
    2: (33.26, 1.85, 31.64, 7.52, 14.3),
    3: (138.38, 2.65, 43.88, 8.3, 1.29),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    2: (-2.1778835, 4.0400475e-06, -3.1861278e-07, -3.9586055e-09, 1.7734959e-10, 3.5468494e-12, 6.396029e-14, 5.3005036e-16, -2.6136079e-17, -1.9118042e-18, -5.8723069e-20, -1.2156635e-21, 2.8874708e-23, 2.9240789e-24, 8.487925e-26, -4.3384731e-28, -2.3606584e-28, 5.2407358e-30, -2.6136189e-32),
    7: (-0.5603509, 1.3033009e-05, -1.4002638e-07, -2.2329731e-09, -1.1879484e-10, -5.1159563e-12, -5.0996932e-14, -1.4128712e-15, -3.1576107e-17, -4.8669673e-19, -5.1082022e-21, 1.9562103e-22, 1.732359e-23, 9.8944182e-25, 4.8652571e-26, 2.275027e-27, 1.0042412e-28, 4.0403627e-30, -2.7681342e-31),
    8: (-0.637424, 1.3727039e-05, -4.5750879e-07, -7.46445e-09, -2.7226852e-10, -2.3491445e-12, -1.3870639e-14, 8.7991146e-16, 5.4338058e-17, 1.9454261e-18, 5.7687095e-20, 1.4909769e-21, 3.7566007e-23, 1.0633827e-24, 4.7684156e-26, -3.4638561e-27, -8.8366011e-29, -1.0686887e-30, 6.5337829e-32),
}  # fmt: skip


def rows(d8, d17, d20):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-145.7504, 1.767, (1.755199, 27.5)),  # 1
        (226.865, 12.117, None),
        (437.886, 10.063, (1.433871, 95.2)),
        (-99.6687, 6.271, None),
        (151.7725, 8.667, (1.433871, 95.2)),  # 5
        (-158.7771, 0.12, None),
        (44.4457, 10.0, (1.59522, 67.7)),
        (242.4168, d8, None),
        (43.5353, 0.8, (2.001003, 29.1)),
        (12.9702, 5.72, None),  # 10
        (-62.7634, 0.8, (1.882997, 40.8)),
        (54.1691, 1.281, None),
        (184.0151, 5.707, (1.808095, 22.8)),
        (-12.591, 0.8, (1.834807, 42.7)),
        (198.3882, 0.12, None),  # 15
        (28.6678, 2.506, (1.620411, 60.3)),
        (118.4885, d17, None),
        (-27.7821, 0.81, (1.772499, 49.6)),
        (96.0813, 2.192, (1.95906, 17.5)),
        (-316.389, d20, None),  # 20
        (0.0, 1.76, None),  # 21: stop
        (-229.7556, 3.712, (1.882997, 40.8)),
        (-34.4068, 2.291, None),
        (70.1113, 6.434, (1.51633, 64.1)),
        (-26.6554, 0.8, (1.882997, 40.8)),  # 25
        (-120.3603, 30.319, None),
        (74.2288, 5.975, (1.518229, 58.9)),
        (-37.9544, 0.12, None),
        (70.3221, 4.519, (1.59522, 67.7)),
        (-43.2892, 0.8, (1.882997, 40.8)),  # 30
        (31.8868, 1.996, None),
        (61.1426, 7.876, (1.59522, 67.7)),
        (-16.7679, 1.156, (1.882997, 40.8)),
        (-74.0798, 6.681, None),
        (292.0314, 5.033, (1.6779, 55.3)),  # 35
        (-34.3381, 0.0, None),
        (0.0, 33.0, (1.608589, 46.4)),
        (0.0, 13.2, (1.516329, 64.1)),
        (0.0, 10.372, None),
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

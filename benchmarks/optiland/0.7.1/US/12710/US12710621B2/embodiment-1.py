"""US12710621B2/embodiment-1: wide-angle lens, 4 elements, 1.89 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 1.89 / 2.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.109, None),  # 1: stop
    (0.7498, 0.278, (1.487, 70.4)),
    (2.0585, 0.069, None),
    (INF, 0.101, None),
    (-4.0551, 0.143, (1.669, 19.5)),  # 5
    (-10.4213, 0.114, None),
    (-1.9481, 0.284, (1.544, 56)),
    (-0.7852, 0.166, None),
    (INF, 0.476, None),
    (-19.2308, 0.23, (1.535, 55.9)),  # 10
    (0.9902, 0.391, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (0.0507711, -3.09811633e-01, 1.84597592e+01, -4.62812007e+02, 6.68611716e+03, -5.59756452e+04, 2.62937657e+05, -6.12120398e+05, 4.82916459e+05, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (4.64007, -3.1342885e-01, 1.28602185e+01, -4.21762388e+02, 7.65617287e+03, -8.47147327e+04, 5.52374627e+05, -1.93898029e+06, 2.80210402e+06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-4.08809, -1.73314486e+00, 4.94753513e+01, -2.36307604e+03, 6.39730666e+04, -1.07773081e+06, 1.15838276e+07, -7.93068688e+07, 3.34052836e+08, -7.87024156e+08, 7.91260567e+08, 0.0, 0.0, 0.0),
    6: (99.0, -2.54271624e-01, -3.13074972e+01, 1.16318381e+03, -2.60497221e+04, 3.71881071e+05, -3.4864301e+06, 2.16960237e+07, -8.85686927e+07, 2.27486272e+08, -3.32688716e+08, 2.10749657e+08, 0.0, 0.0),
    7: (2.72695, 1.62419396e-01, -1.68958244e+01, 4.35961979e+02, -6.35015756e+03, 5.91759739e+04, -3.61694701e+05, 1.46930348e+06, -3.93392208e+06, 6.66449151e+06, -6.46377859e+06, 2.72915389e+06, 0.0, 0.0),
    8: (-0.913754, -2.70237641e-01, 3.65467823e+00, -4.75109442e+01, 6.04838054e+02, -5.54173029e+03, 3.51233219e+04, -1.49207143e+05, 4.30595451e+05, -8.5677452e+05, 1.16728652e+06, -1.04402524e+06, 5.52288828e+05, -1.30641061e+05),
    10: (93.1327, -1.49915918e+00, 1.55298127e+00, 3.73212659e+00, -2.14459183e+01, 5.20185609e+01, -7.60974072e+01, 7.25928961e+01, -4.63417845e+01, 1.96850318e+01, -5.34615076e+00, 8.40391472e-01, -5.81754695e-02, 0.0),
    11: (-0.841155, -1.63154911e+00, 3.92795277e+00, -8.88212416e+00, 1.56819417e+01, -1.98491884e+01, 1.66191743e+01, -7.98313527e+00, 8.79150694e-01, 1.42547478e+00, -9.77647243e-01, 2.99660018e-01, -4.68392889e-02, 3.02152517e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12710621B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

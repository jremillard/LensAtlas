"""US8817390B2/embodiment-5: miniature camera lens, 4 elements, 2.146 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.146 / 2.44
HALF_FIELD = 36.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.0275, None),  # 1: stop
    (1.6, 0.5508, (1.534622, 56.1603)),
    (-1.3657, 0.2228, None),
    (-0.7623, 0.27, (1.635489, 23.9114)),
    (-2.0766, 0.1294, None),  # 5
    (-3.1254, 0.5052, (1.534622, 56.1603)),
    (-0.5, 0.0675, None),
    (-93.0, 0.3, (1.534622, 56.1603)),
    (0.5806, 0.28, None),
    (INF, 0.3, (1.514798, 54.1983)),  # 10
    (INF, 0.385, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.95, -2.783e-01, 9.745e-02, -3.178e+00, -2.582e+00, 0.0, 0.0, 0.0),
    3: (-10.4, -9.113e-01, -5.991e-01, 5.714e+00, -1.313e+01, 4.448e+00, 0.0, 0.0),
    4: (0.2, 3.014e-01, -3.798e+00, 3.832e+01, -1.103e+02, 1.21e+02, 0.0, 0.0),
    5: (-5.5, -1.202e-01, 1.627e+00, -1.24e+01, 4.647e+01, -8.021e+01, 5.04e+01, 0.0),
    6: (14.2, -8.86e-02, 1.798e+00, -1.046e+01, 2.359e+01, -2.476e+01, 1.219e+01, -3.28e+00),
    7: (-3.83, -5.646e-01, 2.368e+00, -7.006e+00, 1.201e+01, -8.972e+00, -3.039e-01, 3.857e+00),
    8: (0.0, -1.39e-01, -7.682e-01, 1.447e+00, -9.301e-01, 0.0, 0.0, 0.0),
    9: (-6.2, -5.009e-01, 8.97e-01, -1.664e+00, 2.156e+00, -1.73e+00, 7.515e-01, -1.367e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8817390B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=INF)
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

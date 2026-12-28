"""US8817390B2/embodiment-3: miniature camera lens, 4 elements, 2.158 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.158 / 2.41
HALF_FIELD = 36.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.045, None),  # 1: stop
    (1.2676, 0.587, (1.534622, 56.1603)),
    (-1.8129, 0.2324, None),
    (-0.5789, 0.27, (1.635489, 23.9114)),
    (-1.0863, 0.0814, None),  # 5
    (-2.5675, 0.4638, (1.534622, 56.1603)),
    (-0.4705, 0.02, None),
    (-100.0, 0.3, (1.534622, 56.1603)),
    (0.5424, 0.28, None),
    (INF, 0.3, (1.514798, 54.1983)),  # 10
    (INF, 0.4747, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.135e-01, -1.939e-01, 5.075e-01, -1.176e+01, 0.0, 0.0, 0.0),
    3: (-41.0, -1.232e+00, 3.398e-01, 1.356e+00, -5.494e+00, 3.441e+00, 0.0, 0.0),
    4: (-0.3501, 2.837e-01, -3.272e+00, 3.821e+01, -1.1e+02, 1.208e+02, 0.0, 0.0),
    5: (-2.9019, 4.75e-02, 2.188e+00, -1.284e+01, 4.564e+01, -7.967e+01, 5.049e+01, 0.0),
    6: (12.4393, 3.463e-01, 1.515e+00, -9.376e+00, 2.296e+01, -2.591e+01, 1.201e+01, -3.6e+00),
    7: (-4.4632, -4.38e-01, 2.61e+00, -7.169e+00, 1.207e+01, -8.519e+00, -2.458e-01, 1.742e+00),
    8: (0.0, -2.85e-02, -6.764e-01, 1.052e+00, -4.537e-01, 2.23e-02, 0.0, 0.0),
    9: (-7.6648, -4.506e-01, 8.781e-01, -1.748e+00, 2.258e+00, -1.741e+00, 7.191e-01, -1.215e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8817390B2/embodiment-3")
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

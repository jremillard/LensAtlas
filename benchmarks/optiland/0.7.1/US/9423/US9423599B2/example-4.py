"""US9423599B2/example-4: zoom lens, 9 elements, 1 to 1.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 151.078
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d6, d8, d18, d20; F/4 is assumed, no result depends on it
    1: (1.0, 4.0, 1.241, 1.087, 0.073, 1.495, -0.000263),
    2: (1.28, 4.0, 0.635, 1.017, 0.185, 1.677, -0.000139),
    3: (1.5, 4.0, 0.357, 0.91, 0.291, 1.777, -0.00036),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    1: (-0.10596, 4.33173e-01, -7.86385e-02, -3.08881e-01, 3.28402e-01, -2.69902e-01, 2.25944e-01, -1.33723e-01, 2.23723e-01, -3.63984e-01, 2.63322e-01, -6.99682e-02, -3.94575e-03, 3.55665e-03),
    2: (12.7069, 4.88484e-01, -4.42258e-01, 1.11661e+00, -2.91172e+00, 5.06696e+00, -5.6887e+00, 3.21687e+00, 3.35956e-01, -6.5636e-01, -1.74142e+00, 2.65971e+00, -1.41614e+00, 2.84312e-01),
}  # fmt: skip


def rows(d4, d6, d8, d18, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-2.397, 0.231, (1.491, 57.58)),  # 1: stop
        (-4.262, 0.511, None),
        (-4.681, 0.073, (1.5182, 58.9)),
        (1.279, d4, None),
        (3.434, 0.219, (1.8061, 33.27)),  # 5
        (-8.099, d6, None),
        (1.353, 0.458, (1.623, 58.16)),
        (-3.783, d8, None),
        (-3.371, 0.051, (1.7847, 25.68)),
        (1.121, 0.018, None),  # 10
        (1.464, 0.135, (1.7725, 49.6)),
        (-4.967, 0.065, None),
        (-1.23, 0.051, (1.5317, 48.84)),
        (1.966, 0.221, None),
        (-11.791, 0.118, (1.623, 58.16)),  # 15
        (-1.472, 0.008, None),
        (2.83, 0.144, (1.623, 58.16)),
        (-2.611, d18, None),
        (INF, 0.045, (1.4875, 70.23)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9423599B2/example-4")
    lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))

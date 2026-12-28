"""US7164541B2/example-2-2: zoom lens, 12 elements, 5.8 to 23.2 mm, f/2.77 to 4.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d11, d19, d23; F/4 is assumed, no result depends on it
    1: (5.8, 2.77, 1.2, 18.5, 7.91, 2.0, 0.990197),
    2: (14.5, 4.0, 14.43, 5.27, 4.12, 5.8, 0.987069),
    3: (23.2, 4.17, 18.7, 1.0, 1.0, 8.92, 0.981007),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.57026e-05, -5.9187e-07, 4.32704e-09, -1.7804e-11),
    12: (0.0, -1.14646e-04, -1.28319e-07, -9.13454e-09, 5.08427e-11),
    20: (0.0, -6.3862e-05, 3.96426e-06, -1.65462e-07, 3.08386e-09),
}  # fmt: skip


def rows(d5, d10, d11, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (120.0, 1.4, (1.84666, 23.78)),  # 1
        (47.947, 4.0, (1.7725, 49.62)),
        (777.812, 0.1, None),
        (34.0, 3.26, (1.62041, 60.34)),
        (174.44, d5, None),  # 5
        (-189.66, 1.0, (1.8061, 40.73)),
        (8.326, 5.48, None),
        (-12.745, 1.0, (1.48749, 70.44)),
        (16.747, 3.56, (1.7495, 35.04)),
        (-25.024, d10, None),  # 10
        (INF, d11, None),  # 11: stop
        (10.726, 3.43, (1.744, 44.9)),
        (-64.74, 0.46, None),
        (22.316, 0.8, (1.69895, 30.05)),
        (7.8, 4.5, (1.48749, 70.44)),  # 15
        (-99.262, 0.8, (1.7552, 27.53)),
        (8.337, 0.68, None),
        (18.012, 2.3, (1.62041, 60.34)),
        (-28.24, d19, None),
        (10.975, 2.2, (1.48749, 70.44)),  # 20
        (30.0, 3.16, None),
        (INF, 3.26, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7164541B2/example-2-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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

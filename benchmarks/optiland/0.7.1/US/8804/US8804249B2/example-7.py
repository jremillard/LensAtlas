"""US8804249B2/example-7: zoom lens, 9 elements, 6.1 to 23.42 mm, f/2.35 to 3.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17
    1: (6.1, 2.35, 0.3, 18.0, 7.29, 2.8),
    2: (11.83, 2.72, 4.7, 7.11, 7.35, 5.79),
    3: (23.42, 3.26, 10.45, 1.0, 9.71, 7.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.51119e-05, -1.33372e-06, 2.50393e-08, -3.94915e-10),
    11: (0.0, -1.38545e-04, -5.62868e-07, 4.99891e-08, 0.0),
    12: (0.0, 7.32966e-05, 5.50415e-07, 4.47338e-08, 0.0),
    16: (0.0, -1.54731e-04, 4.0733e-07, 3.77271e-09, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (23.117, 0.6, (1.92286, 18.9)),  # 1
        (19.0, 3.04, (1.6968, 55.53)),
        (567.677, d3, None),
        (158.228, 0.5, (1.883, 40.76)),
        (8.057, 4.3, None),  # 5
        (-23.534, 0.4, (1.7432, 49.34)),
        (52.059, 0.2, None),
        (17.996, 1.4, (1.92286, 18.9)),
        (108.881, d9, None),
        (INF, 0.1, None),  # 10: stop
        (9.561, 2.49, (1.7432, 49.29)),
        (-42.664, 0.1, None),
        (8.376, 2.09, (1.883, 40.76)),
        (-261.069, 0.4, (1.8081, 22.76)),
        (4.98, d15, None),  # 15
        (12.097, 1.6, (1.52542, 55.78)),
        (107.953, d17, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 20
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8804249B2/example-7")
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

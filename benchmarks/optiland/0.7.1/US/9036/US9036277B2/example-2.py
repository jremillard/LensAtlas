"""US9036277B2/example-2: five-element wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
EPD = 3.02 / 3.1

L1 = L2 = L3 = L4 = (1.535, 56.1)
L5 = (1.634, 23.9)

ROWS = [  # radius, thickness, glass, k, A4, A6
    (84.529, 0.45, L1, 0, 4.189e-04, 5.72e-05),
    (2.77, 0.85, None, 0, 5.528e-03, 8.078e-04),
    (6.436, 0.615, L2, 0, -5.022e-02, 4.1e-03),
    (1.854, 1.669, None, 0, -7.165e-02, 8.411e-03),
    (3.532, 1.327, L3, 0, -1.13e-02, -1.217e-03),
    (-5.113, 0.97, None, 0, -2.008e-02, 1.895e-03),
    (3.758, 1.242, L4, 0, -2.164e-02, -1.941e-03),
    (-1.909, 0.1, None, 0, 2.324e-02, 4.284e-04),
    (-1.767, 0.337, L5, 0, 5.041e-02, -1.857e-03),
    (-11.803, 0.7, None, 0, 2.21e-02, -5.974e-03),
    (INF, 0.7, (1.517, 64.1)),
    (INF, 3.567, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd):
    lens = Optic("US9036277B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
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
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS, 6, EPD).paraxial.f2())}
for number in range(1, 6):
    first = 2 * number - 2  # position in ROWS
    element = build(ROWS[first : first + 2], 1, 0.1)
    out[f"f_element{number}"] = value(element.paraxial.f2())
print(json.dumps(out))

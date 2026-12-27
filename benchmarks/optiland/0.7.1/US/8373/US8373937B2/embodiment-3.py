"""US8373937B2/embodiment-3: two-element miniature lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

ROWS = [  # radius, thickness, glass, k, A4 to A16
    (INF, -0.104, None),
    (0.497, 0.335, (1.53, 55.8), 0.0213205, -1.35579e-01, 5.83765e+00, -1.2161e+01, -2.46772e+02, 2.68401e+03, -5.72799e+03, 4.52619e+03),
    (1.04105, 0.292, None, 9.01904, 6.43032e-01, -1.93627e+01, 2.4455e+02, -6.44429e+02, -9.37903e+03, 4.97092e+04, -4.01151e+03),
    (-1.14293, 0.717, (1.583, 30.2), 9.55693, 2.57182e-01, -3.5789e+01, 4.0037e+02, -1.37003e+03, -1.00493e+04, 5.16904e+04, -4.69971e+04),
    (-1.58826, 0.3, None, 0.868756, -3.80804e-01, 4.57065e+00, -4.39616e+01, 1.94162e+02, -4.52091e+02, 5.3268e+02, -2.53281e+02),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.255, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, epd):
    lens = Optic("US8373937B2/embodiment-3")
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
            is_stop=i == 1,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS, 1.89 / 3).paraxial.f2())}
for number in (1, 2):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = value(build(ROWS[first : first + 2], 0.1).paraxial.f2())
print(json.dumps(out))

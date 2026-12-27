"""US12838420B2/embodiment-8: three-element wide-angle lens, finite object. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
OBJECT_DISTANCE = 20

COVER = (1.517, 64.2)
CEMENT = (1.485, 53.2)

ROWS = [  # radius, thickness, glass, k, A4 to A14
    (INF, 0.1, COVER),
    (INF, 0.01, CEMENT),
    (INF, 0.216, (1.587, 28.3)),
    (0.5467, 0.324, None, 1.02072, 4.925e+00, -3.3315e+01, 1.9174e+03, -3.0546e+04, 2.2885e+05, 0),
    (INF, 0.034, None),
    (0.406, 0.28, (1.534, 56), -1.07166, -2.1079e+00, -9.5451e+02, 1.0717e+05, -5.5236e+06, 1.0093e+08, 0),
    (-0.2071, 0.11, None, -0.579776, 1.5877e+01, 3.1449e+02, -3.0852e+04, 1.1898e+06, -2.508e+07, 2.0517e+08),
    (-0.2626, 0.15, (1.699, 30.1), -1.20383, 2.0489e+01, -3.9737e+02, -1.1632e+03, 2.3135e+05, -6.1719e+06, 4.4844e+07),
    (INF, 0.01, CEMENT),
    (INF, 0.3, COVER),
    (INF, 0.01, CEMENT),
    (INF, 0.1, COVER),
    (INF, 0.092, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd, distance=INF):
    lens = Optic("US12838420B2/embodiment-8")
    lens.surfaces.add(index=0, thickness=distance)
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


out = {"f": value(build(ROWS, 5, 0.55 / 4.7, OBJECT_DISTANCE).paraxial.f2())}
elements = (
    ROWS[2:4],
    ROWS[5:7],
    [ROWS[7], (INF, 0.01, None)],  # plane back of element 3, in air
)
for number, rows in enumerate(elements, start=1):
    out[f"f_element{number}"] = value(build(rows, 1, 0.01).paraxial.f2())
print(json.dumps(out))

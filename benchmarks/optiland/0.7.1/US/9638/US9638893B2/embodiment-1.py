"""US9638893B2/embodiment-1: three-element miniature lens, finite object. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
OBJECT_DISTANCE = 600
HALF_FIELD = 35.87
EPD = 2.42952 / 2.02

ROWS = [  # radius, thickness, glass, k, A4 to A16
    (0.848804821, 0.513, (1.535, 56.07), 0.122106, -6.4332e-04, -2.58026e-02, 1.00186e+00, -4.23805e+00, 9.91922e+00, -1.17917e+01, 8.8741e+00),
    (2.205401548, 0.143, None, 14.5448, -9.87186e-02, 2.63247e+00, -5.88099e+01, 5.75648e+02, -3.00096e+03, 7.91934e+03, -8.51578e+03),
    (INF, 0.263, None),
    (-1.208297825, 0.336, (1.643, 22.47), 0.853809, -7.81909e-01, -8.49939e-01, 3.03407e+01, -3.11976e+02, 1.45641e+03, -2.89774e+03, 1.35594e+03),
    (-2.08494476, 0.214, None, 0.448992, -1.6931e+00, 5.85139e+00, -1.67037e+01, 2.77661e+01, -5.4662e+00, -2.59816e+01, 1.43091e+01),
    (1.177958479, 0.57, (1.544, 56.09), -14.4104, -7.9092e-01, 4.9829e-01, 2.9354e-01, -3.15288e-01, -9.6693e-02, 1.67006e-01, -4.43712e-02),
    (1.410696843, 0.114, None, -3.6109, -5.19895e-01, 4.24519e-01, -3.12444e-01, 1.42703e-01, -2.76209e-02, -3.11872e-03, 1.34499e-03),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.55, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd, distance=INF, angle=0.0):
    lens = Optic("US9638893B2/embodiment-1")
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
    if angle:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS, 3, EPD, OBJECT_DISTANCE, HALF_FIELD).paraxial.f2())}
for number, first in enumerate((0, 3, 5), start=1):  # position in ROWS
    out[f"f_element{number}"] = value(build(ROWS[first : first + 2], 1, 0.1).paraxial.f2())
print(json.dumps(out))

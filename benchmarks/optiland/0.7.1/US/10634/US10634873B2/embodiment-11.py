"""US10634873B2/embodiment-11: miniature camera lens, 4 elements, 2.41 mm, f/1.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 2.41 / 1.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.257, None),  # 1: stop
    (1.317, 0.513, (1.634, 20.4)),
    (2.778, 0.362, None),
    (-28.731, 0.299, (1.634, 20.4)),
    (-5.946, 0.243, None),  # 5
    (-1.02, 0.487, (1.634, 20.4)),
    (-0.791, 0.03, None),
    (1.381, 0.405, (1.634, 20.4)),
    (0.82, 0.5, None),
    (INF, 0.3, (1.508, 64.2)),  # 10
    (INF, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0753, 5.4959e-02, 1.0492e-01, -1.9484e-01, -2.6211e-01, 1.2488e+00, -1.1864e+00, 0.0),
    3: (9.7802, -3.963e-02, -4.5565e-01, 1.0801e+00, -1.3355e+00, -4.6404e+00, 1.1437e+01, -7.6701e+00),
    4: (63.171, -3.6536e-01, 5.7047e-01, -7.7681e+00, 3.6161e+01, -1.0187e+02, 1.4684e+02, -7.9522e+01),
    5: (3.7325, -1.9598e-01, -5.6492e-01, 1.0803e+00, -2.0683e+00, 2.6479e+00, 5.8189e-01, -1.211e+00),
    6: (0.11229, 3.32e-01, -1.0344e+00, 7.8602e-01, 3.5442e+00, -3.5166e+00, -2.0857e+00, 2.6553e+00),
    7: (-6.3936, -1.0902e+00, 3.3258e+00, -8.3756e+00, 1.3896e+01, -1.2822e+01, 6.0361e+00, -1.1414e+00),
    8: (-0.70024, -5.8244e-01, 5.5162e-01, -3.7434e-01, 1.6127e-01, -4.1668e-02, 5.9602e-03, -3.6815e-04),
    9: (-5.1268, -2.4265e-01, 2.1541e-01, -1.4747e-01, 6.6425e-02, -1.9002e-02, 3.0844e-03, -2.113e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10634873B2/embodiment-11")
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

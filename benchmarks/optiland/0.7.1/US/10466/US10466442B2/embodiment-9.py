"""US10466442B2/embodiment-9: telephoto lens, 4 elements, 3.29 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 732.0
STOP = 1
EPD = 3.29 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.018, None),  # 1: stop
    (INF, 0.317, (1.451, 67.8)),
    (INF, 0.018, None),
    (INF, 0.403, (1.508, 64.2)),
    (INF, 0.098, None),  # 5
    (1.964, 0.756, (1.966, 25.5)),
    (4.912, 0.037, None),
    (0.793, 0.382, (1.634, 20.4)),
    (0.608, 0.744, None),
    (-1.13, 0.244, (1.634, 20.4)),  # 10
    (-1.487, 0.276, None),
    (-1.465, 0.611, (1.535, 56)),
    (-0.826, 0.244, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.5654, 9.7911e-02, 4.6181e-02, 2.2083e-01, -2.7401e-01, 7.799e-02),
    9: (-1.1175, 4.858e-01, -7.3103e-02, 1.9935e+00, -7.2919e+00, -4.1882e+00),
    10: (-0.13184, 2.4863e-01, -2.2242e+00, 2.0679e+01, -1.1574e+02, 9.6932e+01),
    11: (-30.284, -6.4304e-02, 5.2059e+00, -7.9275e+00, 1.8318e+01, -5.3225e+01),
    12: (1.8945, 6.3669e-01, -8.751e-01, 8.2904e+00, -1.6693e+01, 1.0725e+01),
    13: (-0.059682, 1.1271e-01, -4.37e-01, 1.9741e+00, -3.4329e+00, 4.027e+00),
}  # fmt: skip

ELEMENTS = {1: 6, 2: 8, 3: 10, 4: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466442B2/embodiment-9")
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

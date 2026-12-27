"""US8724235B2/embodiment-11: miniature camera lens, 3 elements, 2.1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.016, None),  # 1: stop
    (1.46006, 0.411, (1.544, 55.9)),
    (-1.7071, 0.404, None),
    (-0.43512, 0.281, (1.64, 23.3)),
    (-0.61359, 0.035, None),  # 5
    (2.98653, 0.864, (1.535, 56.3)),
    (2.36934, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.302, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-13.1201, 1.08672e-01, -3.365e+00, 1.08331e+01, -4.89049e+01, 5.88533e+00, -3.67348e+01, -2.02297e+01),
    3: (-1.65112, -8.26106e-01, -5.89047e-01, 4.22252e-01, -2.69764e+00, 3.3589e+00, -6.39001e+01, -5.30938e+01),
    4: (-2.5175, -1.58101e+00, 6.9852e+00, 3.215e+01, -1.9136e+02, 2.36149e+02, 8.22089e+01, -2.64909e+01),
    5: (-1.63797, 1.00491e-01, 5.18455e-01, 1.06872e+01, 2.03154e+01, -1.72414e+02, 2.38896e+02, -6.21334e+01),
    6: (2.33802, -6.16755e-01, 1.01421e+00, -8.8215e-01, 4.27718e-01, -8.5262e-02, -2.44353e-01, 2.53656e-01),
    7: (0.258739, -4.26777e-01, 3.2388e-01, -2.32555e-01, 7.99073e-02, -2.84383e-04, -5.99783e-03, -7.84183e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724235B2/embodiment-11")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

"""US8724239B2/embodiment-5: wide-angle lens, 3 elements, 0.96 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 0.96 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.5267, 0.492, (1.65, 21.4)),  # 1
    (6.4947, 0.436, None),
    (INF, 0.055, None),  # 3: stop
    (1.15091, 0.809, (1.535, 56.3)),
    (-0.38786, 0.05, None),  # 5
    (-30.851, 0.266, (1.65, 21.4)),
    (0.68051, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.189, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 8.71569e-01, -1.10666e+00, 8.49603e-01, 6.2597e-01, -1.52167e+00, 8.42381e-01, 0.0),
    2: (0.0, 1.84386e+00, -1.38509e+00, -2.63079e+00, 2.27614e+01, 2.74281e+01, 0.0, 0.0),
    4: (2.28298, -8.52777e-01, 1.09634e+01, -1.44811e+02, 8.99244e+02, -2.23273e+03, 0.0, 0.0),
    5: (-1.1734, 5.69435e-01, -3.57295e+00, 2.61633e+00, 2.90353e+01, -2.06191e+01, -1.46143e+02, 0.0),
    6: (-1.0, -2.84454e+00, 4.50268e+00, -2.85015e+01, 3.25047e+01, -7.55341e+01, 1.68196e+02, 4.21084e+02),
    7: (-2.03021, -3.27004e+00, 1.17121e+01, -3.33613e+01, 5.49134e+01, -4.41293e+01, 4.29278e+00, 1.15323e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724239B2/embodiment-5")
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

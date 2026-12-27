"""US8576496B2/embodiment-10: miniature camera lens, 2 elements, 2.67 mm, f/2.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.67 / 2.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.061, None),  # 1: stop
    (1.231, 1.061, (1.535, 56.3)),
    (INF, 0.378, None),
    (-39.063, 0.978, (1.64, 23.3)),
    (3.544, 0.4, None),  # 5
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.269, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.62393, -2.9501e-01, 3.1912e+00, -1.6802e+01, 4.0863e+01, -3.706e+01, 0.0),
    3: (0.0, -3.5669e-01, 4.6615e-01, -2.4507e+00, 2.6116e+00, -8.729e-01, 0.0),
    4: (-1.0, -4.0997e-01, -2.6855e+00, 1.5318e+01, -5.5963e+01, 1.0047e+02, -9.8837e+01),
    5: (-1.0, -1.745e-01, 7.0184e-02, -1.1194e-01, 1.1916e-01, -7.1522e-02, 1.6803e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576496B2/embodiment-10")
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

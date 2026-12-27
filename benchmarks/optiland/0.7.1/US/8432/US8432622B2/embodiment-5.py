"""US8432622B2/embodiment-5: miniature camera lens, 4 elements, 2.74 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.74 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.64445, 1.005, (1.53, 55.8)),  # 1
    (1.96715, 3.719, None),
    (INF, 0.158, None),  # 3: stop
    (-2.81768, 1.2, (1.53, 55.8)),
    (-0.95766, 0.15, None),  # 5
    (4.7826, 0.5, (1.633, 23.4)),
    (1.30832, 0.496, None),
    (-3.7037, 1.456, (1.53, 55.8)),
    (-1.26085, 1.3, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.892, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.60255, -8.00537e-04, -2.47387e-03, 3.21218e-04, -1.21468e-05),
    2: (-0.602771, -7.96201e-03, -6.97705e-03, 1.58009e-03, -1.0821e-04),
    4: (2.05649, -8.32685e-02, -1.10373e-02, -5.48688e-02, 4.6594e-02),
    5: (-2.43994, -1.26999e-01, 5.00147e-02, -3.26737e-02, 1.22631e-02),
    6: (-1.0, -1.60354e-01, 5.36818e-02, 3.86557e-04, -2.6148e-03),
    7: (-5.0652, -6.13151e-02, 2.13206e-02, -5.46537e-03, 3.07192e-05),
    8: (-13.726, 7.72693e-02, -1.8687e-02, 2.06724e-04, 1.57797e-04),
    9: (-0.775465, 3.6648e-02, -6.59755e-03, 3.08948e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8432622B2/embodiment-5")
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

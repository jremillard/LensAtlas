"""US9019631B2/embodiment-2: miniature camera lens, 2 elements, 2.96 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.96 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.107, None),  # 1: stop
    (1.166, 0.589, (1.544, 55.9)),
    (9.266, 0.575, None),
    (-5.978, 1.385, (1.64, 23.3)),
    (10.307, 0.3, None),  # 5
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.377, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.0163, -6.0455e-02, 9.4695e-01, -5.7706e+00, 1.4825e+01, -1.5991e+01, 0.0),
    3: (-1.0, -1.3625e-01, -4.3123e-01, 6.944e-01, -2.6829e+00, 1.6853e+00, 0.0),
    4: (-30.0, -5.1245e-01, 1.8476e+00, -1.4435e+01, 4.2756e+01, -5.5013e+01, 0.0),
    5: (-30.0, -8.0194e-02, 7.9435e-02, -1.2767e-01, 1.0061e-01, -4.2444e-02, 7.2383e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9019631B2/embodiment-2")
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

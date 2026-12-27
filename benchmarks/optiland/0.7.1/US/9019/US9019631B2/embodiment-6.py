"""US9019631B2/embodiment-6: miniature camera lens, 2 elements, 2.88 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.88 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.063, None),  # 1: stop
    (1.351, 0.601, (1.544, 55.9)),
    (31.318, 0.497, None),
    (29.796, 1.451, (1.64, 23.3)),
    (3.477, 0.3, None),  # 5
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.363, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.4332, -8.963e-02, 7.0199e-01, -6.0871e+00, 1.9161e+01, -2.7566e+01, 0.0),
    3: (-1.0, -3.3025e-01, -9.5569e-02, -8.7432e-01, -1.3199e-01, 1.3923e-01, 0.0),
    4: (50.0, -4.2473e-01, 5.861e-01, -5.943e+00, 1.7413e+01, -2.5525e+01, 0.0),
    5: (-25.525, -2.4536e-03, -8.9757e-03, -1.8666e-02, 1.3224e-02, -4.4429e-03, 6.537e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9019631B2/embodiment-6")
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

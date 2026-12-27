"""US9030761B2/embodiment-2: miniature camera lens, 3 elements, 3.16 mm, f/3.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.16 / 3.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.055, None),  # 1: stop
    (1.852, 0.521, (1.693, 33.7)),
    (2.719, 0.762, None),
    (-3.645, 0.35, (1.514, 56.8)),
    (-4.516, 0.254, None),  # 5
    (0.813, 0.433, (1.535, 55.7)),
    (1.027, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.618, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.90188, -4.2278e-02, 9.275e-01, -5.0579e+00, 1.198e+01, -9.6876e+00),
    3: (4.5981, 3.4524e-02, -8.3971e-02, 2.037e-02, 4.6109e-02, 7.1763e-02),
    4: (1.4994, 3.6911e-02, 3.1918e-01, -5.7959e-01, 4.3179e-01, -1.2595e-01),
    5: (3.3576, -4.2633e-01, 8.6566e-01, -8.4257e-01, 4.2929e-01, -9.199e-02),
    6: (-3.6772, 9.7693e-02, -9.8964e-02, 3.6012e-02, -6.7022e-03, 4.9719e-04),
    7: (-1.24, -6.6071e-02, -1.5953e-02, 1.0381e-02, -2.1259e-03, 1.4974e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9030761B2/embodiment-2")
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

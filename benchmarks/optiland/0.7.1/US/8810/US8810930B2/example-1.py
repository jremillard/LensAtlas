"""US8810930B2/example-1: camera lens, 3 elements, 12.615 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 12.615 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 11.12, None),  # 1: stop
    (13.49904, 4.34, (1.5286, 55.88)),
    (-5.27552, 1.15, None),
    (-3.09327, 3.5, (1.61787, 24.59)),
    (-5.67922, 0.8155, None),  # 5
    (27.96885, 10.78, (1.5286, 55.88)),
    (INF, 1.0, None),
    (INF, 0.65, (1.506872, 65.11)),
    (INF, 0.7279, None),
]

ASPHERES = {  # surface: K, A4, A6
    2: (-6.0935, 2.4885e-05, 0.0),
    3: (-3.4376, -9.4174e-04, 1.456e-05),
    4: (-2.0232, -6.6352e-04, 1.3151e-05),
    5: (-2.5717, -3.7032e-05, -1.8193e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8810930B2/example-1")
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

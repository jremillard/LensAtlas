"""US12271053B2/embodiment-5: wide-angle lens, 4 elements, 2.52 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.52 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (-45.52, 0.6, (1.593, 60.6)),  # 1
    (1.8059, 1.638, None),
    (3.049, 1.595, (1.612, 58.2)),
    (-3.9845, -0.1, None),
    (INF, 0.825, None),  # 5: stop
    (-3.2105, 1.656, (1.535, 56)),
    (-1.2844, 0.05, None),
    (3.8784, 0.5, (1.616, 23.5)),
    (1.7422, 2.0, None),
    (INF, 0.7, (1.508, 64.2)),  # 10
    (INF, 0.537, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (1.35474, -2.52290192e-02, -2.39134656e-02, 1.14670128e-02, -8.04972352e-03, 2.81455615e-03),
    7: (-2.06043, -3.63384084e-03, -1.83922513e-02, 6.52269308e-03, -1.42004621e-03, 1.88847181e-04),
    8: (-67.5013, -6.24629234e-03, 1.83490633e-04, 1.54746317e-03, -2.65114771e-04, 1.1494993e-05),
    9: (-10.9837, -2.79000409e-02, 1.2868396e-02, -3.26165268e-03, 6.37467961e-04, -5.09756469e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12271053B2/embodiment-5")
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

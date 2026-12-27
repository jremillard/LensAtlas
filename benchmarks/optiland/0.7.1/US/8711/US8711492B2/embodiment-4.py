"""US8711492B2/embodiment-4: wide-angle lens, 6 elements, 3.36 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.36 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.958, 1.663, (1.72, 50.4)),  # 1
    (2.5, 1.33, None),
    (11.151, 3.6, (1.805, 25.4)),
    (1200.48, 0.054, None),
    (INF, 0.327, None),  # 5: stop
    (-7.415, 1.716, (1.516, 64.1)),
    (-3.514, 0.1, None),
    (24.809, 3.458, (1.729, 54.7)),
    (-7.01, 0.07, None),
    (13201.975, 0.6, (1.847, 23.8)),  # 10
    (5.5, 0.01, None),
    (5.5, 2.871, (1.729, 54.7)),
    (-17.702, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.5, None),  # 15
    (INF, 0.55, (1.517, 64.2)),
    (INF, 3.342, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (18.05, -2.2784e-03, -1.675e-04, 1.6319e-05, -3.4708e-06),
    9: (1.6354, -3.1197e-04, -4.6504e-06, -1.5713e-06, -4.0133e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8711492B2/embodiment-4")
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

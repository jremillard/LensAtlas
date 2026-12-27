"""US9176305B2/example-5: camera lens, 6 elements, 4.22 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.22 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.7973, 1.75, (1.58913, 61.1)),  # 1
    (3.3248, 1.75, None),
    (15.2662, 2.5, (1.883, 40.8)),
    (-16.9241, 0.25, None),
    (INF, 0.7, None),  # 5: stop
    (-13.0377, 0.8, (1.61396, 25.5)),
    (5.9356, 0.5, None),
    (19.9685, 2.95, (1.6228, 57.1)),
    (-4.0314, 0.15, None),
    (5.2421, 2.85, (1.53389, 56)),  # 10
    (-6.5727, 1.0, None),
    (-4.6926, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 1.1273, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    6: (-1.0, 2.2874648e-02, -7.3248552e-02, 8.6304819e-02, -5.8843144e-02, 2.105482e-02, -3.226641e-03),
    7: (-1.0, 7.9727556e-03, -1.6085553e-02, 7.0973534e-03, 2.3062129e-03, -2.322586e-03, 4.3811914e-04),
    10: (-1.0, 4.5807027e-04, 7.2087549e-04, -7.2020212e-04, 6.7362066e-04, -1.9345653e-04, 2.4661294e-05),
    11: (-1.0, 4.4312281e-03, -6.6536695e-03, 4.5971058e-03, -1.7428058e-03, 3.6191954e-04, -2.6573008e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9176305B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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

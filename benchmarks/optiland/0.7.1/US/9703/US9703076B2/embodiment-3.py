"""US9703076B2/embodiment-3: camera lens, 5 elements, 1.888 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.888 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.91929, 8.0, (1.6935, 53.2008)),  # 1
    (8.93712, 4.534054, None),
    (-10.9314, 2.589981, (1.565, 58)),
    (4.1986, 1.90945, None),
    (8.94698, 15.09451, (1.65, 21.4)),  # 5
    (6.88751, 0.201138, None),
    (INF, 0.05, None),  # 7: stop
    (5.44657, 0.862168, (1.516798, 64.1983)),
    (-8.20618, 0.05, None),
    (5.40478, 7.623778, (1.565, 58)),  # 10
    (-16.3661, 0.5, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 1.681977, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-33.842328, 1.43925e-04, -2.85464e-07, -6.9303e-08, -8.85926e-10, 4.42588e-11, -3.43828e-13),
    4: (-0.315478, 1.1474e-03, -5.72737e-07, 3.0567e-06, -3.27619e-08, -1.1052e-08, -1.0768e-10),
    5: (-10.519855, 1.1288e-03, 3.59028e-05, -1.51872e-07, -3.89178e-07, 4.04119e-08, -1.25684e-09),
    6: (-3.827857, 1.87353e-03, -2.66821e-04, 1.3031e-04, -2.79158e-05, 3.59518e-07, -3.11858e-10),
    10: (-6.429362, 4.28284e-03, -4.51504e-04, 4.19721e-05, -4.57813e-06, 2.9148e-08, -6.4868e-10),
    11: (-33.686156, 5.2407e-03, 8.96886e-05, 2.69984e-05, 3.20948e-06, -3.29288e-09, 1.51926e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9703076B2/embodiment-3")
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

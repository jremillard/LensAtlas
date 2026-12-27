"""US9417438B2/embodiment-8: wide-angle lens, 5 elements, 1.59 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.59 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.304, 0.28, (1.57, 37)),  # 1
    (19.522, 0.383, None),
    (INF, 0.048, None),  # 3: stop
    (22.568, 0.337, (1.544, 55.9)),
    (-10.563, 0.039, None),  # 5
    (2.177, 0.2, (1.633, 23.4)),
    (1.65, 0.063, None),
    (97.912, 0.857, (1.544, 55.9)),
    (-0.516, 0.03, None),
    (0.835, 0.25, (1.633, 23.4)),  # 10
    (0.391, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.422, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-75.559, 3.8881e-01, -2.0241e-01, -1.454e-01, 1.3344e+00, -2.7084e+00, 2.9313e+00, -1.3856e+00),
    2: (-11.374, 5.2532e-01, 5.0834e-01, -7.146e+00, 2.8565e+01, -5.2805e+01, 4.2574e+01, -1.1811e+01),
    4: (-90.0, -7.3037e-02, -3.0287e+00, 1.8549e+01, -8.9968e+01, 0.0, 0.0, 0.0),
    5: (-90.0, -2.0064e+00, 8.7407e+00, -5.3352e+01, 1.6433e+02, -2.2602e+02, 0.0, 0.0),
    6: (6.6634, -2.6238e+00, 8.8377e+00, -4.5345e+01, 1.3105e+02, -1.5898e+02, 7.0505e+01, 0.0),
    7: (-24.371, -1.9032e-01, -1.6586e+00, 9.7925e+00, -3.0907e+01, 4.6718e+01, -2.4655e+01, 0.0),
    8: (-90.0, 3.6189e-01, -1.8631e+00, 7.7586e+00, -2.116e+01, 2.9501e+01, -1.5697e+01, 0.0),
    9: (-1.9954, 3.1306e-01, -2.6823e+00, 7.6673e+00, -1.2743e+01, 1.2421e+01, -5.1096e+00, 1.2446e-01),
    10: (-12.094, 1.2517e-02, -1.8563e+00, 4.7948e+00, -6.6308e+00, 4.9182e+00, -1.814e+00, 2.5983e-01),
    11: (-3.7218, -4.532e-01, 4.0533e-01, -2.2523e-01, -3.6894e-03, 7.1779e-02, -3.3361e-02, 4.9345e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9417438B2/embodiment-8")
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

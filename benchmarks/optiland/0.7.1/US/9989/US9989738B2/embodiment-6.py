"""US9989738B2/embodiment-6: camera lens, 7 elements, 3.197 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.197 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (65.54272372, 3.432, (1.702, 41.15)),  # 1
    (9.468859275, 6.548, None),
    (-33.40025355, 2.029, (1.564, 60.67)),
    (9.120256104, 1.867, None),
    (25.80118627, 17.777, (1.65, 21.4)),  # 5
    (-100.9252396, 2.666, None),
    (INF, -1.189, None),  # 7: stop
    (9.019390097, 2.847, (1.565, 58)),
    (-8.080749176, 1.507, None),
    (-37.37826889, 0.814, (1.65, 21.4)),  # 10
    (7.896963025, 1.081, None),
    (14.6055163, 3.844, (1.571, 52.95)),
    (-7.497830214, 0.05, None),
    (6.381386989, 1.082, (1.65, 21.4)),
    (4.979362582, 1.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 3.859, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (9.759016, 3.764557e-05, -6.2452e-07, 2.301827e-08, -2.976928e-10),
    6: (-29.12125, 5.390568e-04, -1.751594e-05, 3.115829e-07, -3.702664e-09),
    8: (-1.072441, 8.756547e-04, -1.467372e-05, 1.72478e-07, 3.81686e-09),
    9: (-8.793291, 3.586702e-04, -1.246489e-05, 4.079605e-07, -3.849443e-09),
    10: (22.03731, -1.155994e-03, 4.799294e-05, -2.765902e-07, -2.573971e-08),
    11: (-12.76769, -5.965575e-04, 6.857593e-05, 1.777644e-06, -8.299374e-08),
    14: (-0.4073293, -2.189264e-03, -1.003559e-04, 9.841005e-06, -1.987542e-07),
    15: (-1.124367, -7.902172e-04, -7.598264e-05, 1.279598e-05, -1.604825e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9989738B2/embodiment-6")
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

"""US12782688B2/embodiment-8: wide-angle lens, 9 elements, 5.82 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 5.82 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.0, 1.01, (1.572, 57.5)),  # 1
    (4.2581, 1.778, None),
    (INF, 0.324, None),
    (-15.8644, 1.555, (1.697, 16.3)),
    (-14.9154, 0.378, None),  # 5
    (INF, -0.054, None),  # 6: stop
    (28.6692, 0.95, (1.805, 25.5)),
    (13.2215, 1.729, None),
    (354.6948, 3.075, (1.804, 46.6)),
    (-9.434, -1.264, None),  # 10
    (INF, 2.778, None),
    (-100.0, 2.353, (1.772, 49.6)),
    (-11.2766, 0.796, None),
    (19.6418, 4.59, (1.544, 56)),
    (-8.7731, 0.03, (1.485, 53.2)),  # 15
    (-8.7731, 1.165, (1.697, 16.3)),
    (21.0901, 1.591, None),
    (7.2392, 3.152, (1.566, 37.4)),
    (12.0748, 1.0, None),
    (INF, 0.9, (1.517, 64.2)),  # 20
    (INF, 1.158, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (21.2542, -3.446e-04, 2.4e-04, -7.982e-05, 1.601e-05, -1.658e-06, 8.538e-08, -1.551e-09),
    5: (-6.48573, -7.415e-04, 4.326e-04, -1.655e-04, 3.216e-05, -3.143e-06, 1.388e-07, -2.13e-09),
    14: (9.12006, -2.83e-04, 1.247e-05, -8.557e-07, 2.685e-08, -4.03e-10, 0.0, 0.0),
    15: (1.31829, 1.232e-03, -2.465e-04, 1.965e-05, -7.22e-07, 1.285e-08, -7.955e-11, 0.0),
    16: (1.31829, 1.232e-03, -2.465e-04, 1.965e-05, -7.22e-07, 1.285e-08, -7.955e-11, 0.0),
    17: (-25.4555, -1.052e-03, 1.245e-05, 3.991e-07, 2.858e-08, -1.72e-09, 1.986e-11, 0.0),
    18: (-7.71619, -1.829e-04, -5.985e-05, 3.953e-07, 7.64e-08, -6.065e-10, -3.124e-11, -2.03e-13),
    19: (-17.1818, 4.989e-04, -6.52e-05, 2.2e-06, -2.246e-08, -1.274e-09, 1.021e-10, -2.349e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 12, 6: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782688B2/embodiment-8")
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

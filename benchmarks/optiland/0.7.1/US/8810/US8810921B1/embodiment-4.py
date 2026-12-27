"""US8810921B1/embodiment-4: miniature camera lens, 5 elements, 3.5 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.5 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.138, None),  # 1: stop
    (1.876, 0.369, (1.535, 55.7)),
    (2.016, 0.082, None),
    (1.68, 0.384, (1.544, 55.9)),
    (7.599, 0.307, None),  # 5
    (-3.216, 0.439, (1.64, 23.3)),
    (26.366, 0.133, None),
    (38.78, 0.915, (1.544, 55.9)),
    (-1.323, 0.35, None),
    (1.77, 0.373, (1.544, 55.9)),  # 10
    (0.811, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.391, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.7904, 1.3058e-01, -1.5256e-02, -5.5743e-01, 1.5032e+00, -2.1041e+00, 1.5344e+00, -5.5299e-01),
    3: (-9.0468, -7.5692e-02, -1.8656e-01, 3.0255e-01, -8.376e-01, 8.9022e-01, -2.99e-01, -1.0451e-01),
    4: (-3.0347, -1.0292e-01, -1.5828e-01, 2.1321e-01, -8.542e-01, 7.5425e-01, -3.4386e-01, 2.142e-01),
    5: (-15.387, -8.2622e-02, -1.5455e-01, 1.3519e-02, -3.7999e-01, 5.654e-01, -2.1527e-01, 6.2571e-02),
    6: (1.5718, -1.8314e-01, -1.5198e-01, 3.6174e-01, -6.2881e-01, 1.131e+00, -8.2482e-01, 2.0267e-01),
    7: (-1.0, -1.4088e-01, 2.0301e-01, -5.2003e-01, 7.319e-01, -4.4687e-01, 1.055e-01, -4.8278e-04),
    8: (-20.0, -4.9962e-02, 3.9502e-01, -9.251e-01, 1.0446e+00, -6.2946e-01, 1.9093e-01, -2.2743e-02),
    9: (-2.4573, -1.5521e-02, 1.1358e-01, -7.6652e-02, 9.5869e-03, 1.6472e-02, -8.9702e-03, 1.359e-03),
    10: (-18.019, -1.4774e-01, 5.7248e-02, -1.6308e-02, 4.3131e-03, -8.3559e-04, 1.0804e-04, -8.7888e-06),
    11: (-3.8813, -1.2257e-01, 5.5511e-02, -1.8736e-02, 4.1165e-03, -5.7251e-04, 4.6305e-05, -1.6703e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8810921B1/embodiment-4")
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

"""US9784945B1/embodiment-3: wide-angle lens, 4 elements, 3.26 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.26 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.455, 1.237, (1.544, 55.9)),  # 1
    (3.923, 2.131, None),
    (INF, 0.134, None),  # 3: stop
    (3.793, 1.916, (1.544, 55.9)),
    (-1.701, 0.12, None),  # 5
    (-5.761, 0.889, (1.535, 55.7)),
    (-7.464, 0.28, None),
    (17.522, 0.664, (1.64, 23.3)),
    (3.33, 0.45, None),
    (INF, 0.7, (1.517, 64.2)),  # 10
    (INF, 1.303, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-90.0, 2.6023e-02, -7.0173e-03, 1.3866e-03, -2.0181e-04, 1.6431e-05, -5.4507e-07),
    2: (-50.567, 1.507e-01, -9.6247e-02, 5.8049e-02, -2.2531e-02, 4.7548e-03, -3.9879e-04),
    4: (-75.837, 1.4426e-01, -2.5819e-01, 3.2743e-01, -2.6735e-01, 1.1803e-01, -2.0658e-02),
    5: (-2.4032, 8.283e-02, -4.3684e-02, -3.2178e-02, 3.9521e-02, -1.5453e-02, 2.1382e-03),
    6: (-25.794, 9.7693e-02, -5.576e-02, -5.4057e-03, 1.558e-02, -6.5808e-03, 9.4097e-04),
    7: (11.939, -2.2203e-01, 1.6094e-01, -7.6366e-02, 2.6249e-02, -6.2691e-03, 7.456e-04),
    8: (-36.06, -3.1869e-01, 8.1974e-02, 5.1282e-02, -4.0969e-02, 1.0601e-02, -9.5102e-04),
    9: (-0.76093, -1.3933e-01, 5.5184e-02, -1.311e-02, 1.6995e-03, -1.0927e-04, 3.3346e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9784945B1/embodiment-3")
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

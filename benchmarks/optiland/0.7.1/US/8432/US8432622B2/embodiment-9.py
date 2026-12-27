"""US8432622B2/embodiment-9: wide-angle lens, 4 elements, 1.78 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.78 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.9603, 0.717, (1.535, 56.3)),  # 1
    (2.49569, 2.07, None),
    (INF, 0.145, None),  # 3: stop
    (-9.8785, 1.555, (1.535, 56.3)),
    (-0.66927, 0.316, None),  # 5
    (-1.02967, 0.4, (1.607, 26.6)),
    (1.07399, 0.118, None),
    (1.29018, 1.777, (1.535, 56.3)),
    (-1.33379, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),  # 10
    (INF, 0.602, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.0, 9.76518e-03, -4.30502e-04, 2.52885e-06, 3.01439e-07),
    2: (-0.00531971, 1.25356e-02, 1.25394e-03, 2.24508e-04, -2.68964e-04),
    4: (-14.241, -1.35093e-01, 3.80655e-02, -7.0767e-01, 7.28094e-01),
    5: (-2.31528, -1.09211e-01, -9.74569e-03, 9.38469e-04, -1.58212e-02),
    6: (-5.50718, -4.49345e-02, 6.15831e-03, 3.66338e-03, 2.55534e-04),
    7: (-15.2287, -1.48106e-02, 4.87647e-03, -1.12594e-03, -8.44516e-05),
    8: (-20.0, 1.25664e-02, -1.63343e-03, 3.86538e-04, 0.0),
    9: (-1.05412, 2.45512e-02, -4.18749e-03, 1.93976e-03, 2.26974e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8432622B2/embodiment-9")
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

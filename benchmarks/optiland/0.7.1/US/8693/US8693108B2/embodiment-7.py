"""US8693108B2/embodiment-7: miniature camera lens, 5 elements, 2.92 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.92 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.102, None),  # 1: stop
    (1.496, 0.638, (1.544, 55.9)),
    (-10.165, 0.213, None),
    (-1.459, 0.23, (1.64, 23.3)),
    (-2.849, 0.171, None),  # 5
    (-18.182, 0.333, (1.544, 55.9)),
    (-5.95, 0.148, None),
    (-1.93, 0.514, (1.544, 55.9)),
    (-0.662, 0.122, None),
    (4.889, 0.343, (1.535, 56.3)),  # 10
    (0.653, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.454, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.3333, 1.5671e-02, 8.3816e-02, -8.9932e-01, 2.5999e+00, -4.0854e+00, 1.3267e+00),
    3: (-1.0, -1.8468e-01, -3.1972e-01, 2.2078e-01, -1.3224e+00, 2.1945e+00, -1.1185e+00),
    4: (-0.51768, -2.0547e-02, -8.4865e-02, -9.9669e-01, 1.3953e+00, 7.3399e-01, -7.7139e-01),
    5: (-56.222, -7.7578e-02, 4.4681e-01, -6.9518e-01, -3.979e-01, 1.7484e+00, -1.2317e+00),
    6: (-90.0, -1.5529e-01, 2.5957e-01, -1.6323e+00, 4.25e+00, -7.1276e+00, 4.1872e+00),
    7: (18.666, -2.2486e-01, -3.8789e-01, 1.3174e+00, -1.7764e+00, 9.1223e-01, 2.4881e-02),
    8: (0.19126, -9.9754e-02, -3.7898e-01, 5.1674e-01, 9.4753e-01, -1.4846e+00, 5.2377e-01),
    9: (-3.8675, -3.4289e-01, 5.0819e-01, -9.5457e-01, 1.4062e+00, -9.0104e-01, 2.0137e-01),
    10: (-90.0, -2.2832e-01, 3.1804e-02, 8.9725e-02, -8.8546e-02, 3.4591e-02, -4.7645e-03),
    11: (-5.1884, -2.0419e-01, 1.5142e-01, -8.8758e-02, 3.2327e-02, -6.7679e-03, 6.0782e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8693108B2/embodiment-7")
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

"""US8896937B1/embodiment-8: miniature camera lens, 4 elements, 1.51 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.51 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.031, 0.258, (1.544, 55.9)),  # 1
    (-6.3, -0.014, None),
    (INF, 0.215, None),  # 3: stop
    (-1.072, 0.2, (1.633, 23.4)),
    (-3.587, 0.053, None),  # 5
    (-1.541, 0.381, (1.544, 55.9)),
    (-0.432, 0.04, None),
    (0.777, 0.21, (1.535, 55.7)),
    (0.35, 0.5, None),
    (INF, 0.175, (1.517, 64.2)),  # 10
    (INF, 0.184, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (2.8929, -3.9221e-01, -1.4526e+01, 2.4728e+02, -2.98e+03, 1.8477e+04, -6.1904e+04, 8.4366e+04),
    2: (-27.069, -5.9912e-01, -3.2788e+01, 9.7816e+02, -1.7928e+04, 1.8115e+05, -9.5446e+05, 2.0654e+06),
    4: (-10.947, -3.3267e+00, 2.8544e+01, -6.0808e+02, 6.4802e+03, -3.2936e+04, 8.1689e+04, -7.9096e+04),
    5: (-89.977, -5.2574e-01, 1.2705e+01, -1.662e+02, 8.5965e+02, -2.024e+03, 2.2393e+03, -9.4231e+02),
    6: (-1.0, 1.9223e+00, 2.5959e+00, -7.7974e+01, 4.1674e+02, -1.0391e+03, 1.2278e+03, -5.4994e+02),
    7: (-5.4451, -2.5244e+00, 1.7396e+01, -7.6435e+01, 2.9758e+02, -6.8425e+02, 7.6459e+02, -3.2256e+02),
    8: (-5.7367, -1.0643e+00, 9.7946e-01, 1.0195e+00, -2.774e+00, 2.4741e+00, -1.0618e+00, 1.69e-01),
    9: (-4.0193, -7.4004e-01, 8.6395e-01, -5.5405e-01, -9.1522e-02, 3.6266e-01, -1.9242e-01, 3.2555e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8896937B1/embodiment-8")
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

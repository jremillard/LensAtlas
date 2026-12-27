"""US8724239B2/embodiment-7: wide-angle lens, 3 elements, 0.89 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 0.89 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-23.618328, 0.256, (1.514, 56.8)),  # 1
    (0.847324, 0.556, None),
    (INF, -0.003, None),  # 3: stop
    (1.008607, 0.709, (1.566, 61.1)),
    (-0.388975, 0.05, None),  # 5
    (-5.706234, 0.24, (1.64, 23.3)),
    (0.784887, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.289, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 1.51059e+00, -2.94343e+00, 2.59719e+00, -1.09962e+00, 4.52549e-03),
    2: (-1.12327, 2.85015e+00, 1.12772e+01, -8.7811e+01, 2.22251e+02, 0.0),
    4: (-62.3732, 5.844e+00, -1.12538e+02, 1.21831e+03, -6.50842e+03, 0.0),
    5: (-0.836867, 2.3603e+00, -2.56736e+01, 1.33461e+02, -3.18978e+02, 0.0),
    6: (-294.983, -1.26038e+00, -2.06275e+01, 1.01029e+02, -2.88252e+02, -5.86459e+00),
    7: (-0.625489, -3.15904e+00, 6.41351e+00, -1.29752e+01, 1.35893e+01, -2.78031e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724239B2/embodiment-7")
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

"""US8576498B2/table-19: miniature camera lens, 5 elements, 3.64 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.64 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.601949, 0.556, (1.53, 55.8)),  # 1
    (-146.146049, 0.062, None),
    (INF, 0.008, None),  # 3: stop
    (4.628866, 0.391, (1.634, 23.8)),
    (1.679397, 0.416, None),  # 5
    (-8.439197, 0.508, (1.535, 56.3)),
    (-2.007234, 0.608, None),
    (-0.808228, 0.289, (1.607, 26.6)),
    (-1.17808, 0.07, None),
    (1.075468, 0.596, (1.535, 56.3)),  # 10
    (1.089824, 0.405, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.511, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.961127, -1.23067e-02, -5.22076e-03, 2.71318e-03, -5.55961e-03, 4.07225e-03, 0.0, 0.0),
    2: (20.0, 2.8222e-03, 9.39532e-02, -1.64406e-01, 1.84195e-01, -9.72212e-02, 0.0, 0.0),
    4: (8.17125, -1.13399e-01, 1.19094e-01, -1.73535e-01, 1.34584e-01, -9.56996e-02, 0.0, 0.0),
    5: (0.955319, -1.21421e-01, 7.88987e-02, -6.01553e-02, 1.04269e-01, -6.11421e-02, 0.0, 0.0),
    6: (20.0, -8.98736e-02, -1.88241e-01, 3.88412e-01, -7.89076e-01, 6.29515e-01, 0.0, 0.0),
    7: (-8.31356, -1.65464e-01, -6.7736e-02, 1.21137e-01, -1.72041e-01, 7.93465e-02, 0.0, 0.0),
    8: (-5.93838, -6.54219e-02, -2.43177e-02, 8.9644e-02, -1.64081e-02, -1.15833e-02, 2.7255e-03, 0.0),
    9: (-3.97892, -4.85093e-02, -3.87999e-02, 8.67309e-02, -3.88205e-02, 1.29346e-02, -2.93373e-03, 0.0),
    10: (-7.52866, -1.62316e-01, -1.42159e-02, 3.41635e-02, -1.41233e-02, -6.80762e-04, 1.73516e-03, -2.64387e-04),
    11: (-4.10697, -1.14341e-01, 3.43945e-02, -6.84089e-03, -8.78604e-05, 1.19797e-04, 2.19126e-05, -6.10152e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576498B2/table-19")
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

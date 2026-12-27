"""US8456758B1/embodiment-2: miniature camera lens, 5 elements, 3.53 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.53 / 2.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.079, None),  # 1: stop
    (2.17341, 0.488, (1.535, 56.3)),
    (-8.2645, 0.144, None),
    (-49.7659, 0.24, (1.634, 23.8)),
    (3.0859, 0.222, None),  # 5
    (10.9425, 0.567, (1.535, 56.3)),
    (-2.87618, 0.281, None),
    (-0.80183, 0.29, (1.535, 56.3)),
    (-1.21252, 0.22, None),
    (0.93578, 0.682, (1.535, 56.3)),  # 10
    (0.8746, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.571, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.66123, -2.73318e-02, -2.45328e-02, -1.26022e-01, 1.37152e-01, -1.80996e-01, -2.10085e-02, 0.0),
    3: (14.3813, -1.42297e-01, 7.134e-02, -1.38075e-01, 9.40797e-03, -2.63369e-02, 6.91512e-03, 0.0),
    4: (20.0, -2.43416e-01, 4.56479e-01, -4.42867e-01, 1.4991e-01, 2.18251e-02, 1.65083e-03, 0.0),
    5: (-21.5151, -1.37105e-01, 3.17429e-01, -2.98057e-01, 1.05315e-01, 1.53085e-02, -3.67513e-02, 0.0),
    6: (35.1112, -9.69559e-02, -8.81104e-02, 1.39598e-01, 2.91333e-02, -2.78326e-01, 3.43775e-01, -1.61568e-01),
    7: (-50.0, -2.34781e-02, -1.61659e-01, 1.33306e-01, -3.97206e-02, -5.13183e-03, -1.68104e-03, 0.0),
    8: (-6.13574, 7.40164e-02, -4.47148e-01, 4.44522e-01, -1.51419e-01, 1.47426e-02, -8.35964e-03, 1.91229e-04),
    9: (-0.470796, 1.19198e-01, -1.33369e-01, 4.67754e-02, 6.23436e-02, -6.84953e-03, -2.00804e-02, 6.07389e-03),
    10: (-5.29221, -1.57147e-01, 5.23109e-02, -1.26638e-02, 1.64198e-03, 5.11461e-04, -1.83918e-04, 1.46899e-05),
    11: (-3.79578, -8.19015e-02, 2.9587e-02, -8.17949e-03, 1.53418e-03, -1.74879e-04, 9.22891e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456758B1/embodiment-2")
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

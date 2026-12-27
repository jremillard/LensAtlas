"""US12032138B2/embodiment-3: miniature camera lens, 5 elements, 1.684 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.684 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.064082872, 0.286, (1.671, 19.23)),  # 1
    (-2.753149855, 0.393, None),
    (INF, 0.041, None),  # 3: stop
    (150.0, 0.473, (1.535, 55.69)),
    (-1.386827981, 0.106, None),  # 5
    (-1.83050415, 0.23, (1.671, 19.23)),
    (-4.700797107, 0.166, None),
    (-1.090933961, 0.632, (1.535, 55.69)),
    (-0.412195389, 0.025, None),
    (1.336497305, 0.296, (1.635, 23.96)),  # 10
    (0.464817917, 0.401, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.538, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-142.6271, 2.525482e-02, 2.230567e-01, -7.531966e-01, 1.511822e+00, -1.979705e+00, 1.682815e+00, -8.809405e-01, 2.555679e-01, -3.126661e-02),
    2: (-36.55427, 1.867594e-01, -5.506207e-01, 1.558697e+00, -2.988408e+00, 3.605559e+00, -2.509457e+00, 8.526472e-01, -5.905563e-02, -2.396073e-02),
    4: (-1500.0, -5.597762e-01, 9.857601e+00, 2.529464e+01, -6.285743e+03, 1.364299e+05, -1.453366e+06, 8.545599e+06, -2.656006e+07, 3.407416e+07),
    5: (-10.23944, -2.469643e+00, 2.534838e+01, -3.287408e+02, 2.445355e+03, -1.051996e+04, 2.545814e+04, -3.15848e+04, 1.464443e+04, 0.0),
    6: (6.240956, -1.961292e+00, -3.26015e+00, 2.71735e+02, -4.404751e+03, 3.45012e+04, -1.504785e+05, 3.747634e+05, -4.986627e+05, 2.753043e+05),
    7: (-67.79407, -1.73091e+00, 1.355883e+01, -5.426903e+01, -4.041995e+00, 7.037535e+02, -2.443155e+03, 3.963962e+03, -3.238982e+03, 1.074991e+03),
    8: (-7.703244, -1.445576e+00, 1.188288e+01, -1.959826e+01, -1.05508e+02, 5.574518e+02, -1.150325e+03, 1.259343e+03, -7.265073e+02, 1.748685e+02),
    9: (-3.998071, -2.044199e+00, 1.180432e+01, -5.422858e+01, 1.832942e+02, -4.071941e+02, 5.649029e+02, -4.677351e+02, 2.109765e+02, -3.987533e+01),
    10: (-2.839178, -6.067516e-03, -1.077204e-01, -6.157438e-02, 1.425055e-01, -1.011132e-01, 5.107061e-02, -1.984562e-02, 4.69305e-03, -4.66077e-04),
    11: (-5.300994, 5.390889e-02, -1.787022e-01, 9.983482e-02, -8.136932e-03, -1.762096e-02, 9.231451e-03, -1.845429e-03, 1.006827e-04, 7.99818e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12032138B2/embodiment-3")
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

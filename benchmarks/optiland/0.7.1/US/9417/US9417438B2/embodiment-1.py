"""US9417438B2/embodiment-1: wide-angle lens, 5 elements, 1.57 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.57 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.639, 0.28, (1.544, 55.9)),  # 1
    (28.123, 0.387, None),
    (INF, 0.049, None),  # 3: stop
    (-93.005, 0.367, (1.544, 55.9)),
    (-3.128, 0.031, None),  # 5
    (2.431, 0.2, (1.639, 23.5)),
    (1.757, 0.093, None),
    (-5.015, 0.763, (1.544, 55.9)),
    (-0.553, 0.03, None),
    (0.871, 0.268, (1.639, 23.5)),  # 10
    (0.443, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.418, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 4.007e-01, -2.4834e-01, 3.8421e-02, 8.9958e-01, -2.0699e+00, 2.4485e+00, -1.2505e+00),
    2: (-11.374, 5.319e-01, 6.3515e-01, -8.0922e+00, 3.2418e+01, -6.0276e+01, 4.8954e+01, -1.3666e+01),
    4: (-90.0, -1.4825e-01, -2.3425e+00, 1.2653e+01, -7.424e+01, 0.0, 0.0, 0.0),
    5: (7.0928, -2.4101e+00, 1.2107e+01, -6.1745e+01, 1.7456e+02, -2.2602e+02, 0.0, 0.0),
    6: (3.9526, -2.7744e+00, 9.7773e+00, -4.3459e+01, 1.2494e+02, -1.5898e+02, 7.0505e+01, 0.0),
    7: (-15.804, -2.3568e-01, -1.6251e+00, 1.0149e+01, -3.1663e+01, 4.6718e+01, -2.4655e+01, 0.0),
    8: (22.153, 5.5799e-01, -1.8629e+00, 7.5642e+00, -2.1397e+01, 3.0215e+01, -1.6109e+01, -2.9152e-02),
    9: (-1.8066, 3.2051e-01, -2.6494e+00, 7.695e+00, -1.2716e+01, 1.2469e+01, -5.0692e+00, 0.0),
    10: (-9.3891, 2.3852e-02, -1.8558e+00, 4.7931e+00, -6.6323e+00, 4.9194e+00, -1.8116e+00, 2.608e-01),
    11: (-3.5545, -4.37e-01, 3.6336e-01, -1.6404e-01, -6.7247e-02, 1.1317e-01, -4.8003e-02, 7.0845e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9417438B2/embodiment-1")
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

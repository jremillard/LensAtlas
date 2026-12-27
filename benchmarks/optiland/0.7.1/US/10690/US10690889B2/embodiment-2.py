"""US10690889B2/embodiment-2: miniature camera lens, 5 elements, 8.539 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.539 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.303, None),  # 1: stop
    (8.261790636, 0.597, (1.5441, 56.0637)),
    (33.88528486, 0.1, None),
    (4.871581331, 0.602, (1.5441, 56.0637)),
    (-10.64941939, 0.112, None),  # 5
    (16.66358676, 0.423, (1.5441, 56.0637)),
    (7.498968538, 0.141, None),
    (39.92299055, 0.557, (1.66099, 20.3809)),
    (3.421821492, 2.283, None),
    (2.663392777, 2.0, (1.5441, 56.0637)),  # 10
    (3.85755117, 0.696, None),
    (INF, 0.15, (1.517, 64.135)),
    (INF, 2.655, None),
]

ASPHERES = {  # surface: K, A4, A6
    2: (-0.5184188, 3.117864e-03, -4.246085e-04),
    3: (0.0, -3.773439e-03, 2.016456e-04),
    4: (0.0, -1.53883e-02, 5.55763e-04),
    5: (0.0, 1.31353e-02, -7.759606e-04),
    6: (0.0, 6.067038e-03, 1.338885e-04),
    7: (0.0, -3.655604e-03, -1.186778e-04),
    8: (0.0, 1.285862e-02, -4.433928e-04),
    9: (0.0, -1.269065e-02, 2.016342e-03),
    10: (-2.294827, 3.028643e-03, -8.845356e-04),
    11: (0.9205219, -1.293221e-03, -1.779086e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10690889B2/embodiment-2")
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

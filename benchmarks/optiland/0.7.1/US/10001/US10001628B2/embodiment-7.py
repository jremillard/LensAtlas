"""US10001628B2/embodiment-7: camera lens, 6 elements, 1.998 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.998 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.62430692, 3.444, (1.565, 58)),  # 1
    (5.051306475, 11.307, None),
    (-29.30807508, 2.332, (1.497, 81.61)),
    (9.268775637, 2.317, None),
    (16.62741983, 18.31, (2.003, 19.32)),  # 5: stop
    (42.53643586, 0.407, None),
    (INF, 0.0, None),
    (15.89888189, 8.589, (1.565, 58)),
    (-6.395166287, 0.063, None),
    (9.367929774, 3.875, (1.639, 44.87)),  # 10
    (-12.33074651, 0.081, None),
    (-11.7098406, 7.95, (2.003, 19.32)),
    (328.4082186, 0.45, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.038, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-19.97475, -2.443943e-06, 1.317317e-09, 2.51095e-12, -1.268783e-15),
    2: (-1.066196, 1.709912e-04, 1.291454e-07, -3.628815e-09, -1.416425e-10),
    8: (-46.30995, 6.564743e-04, -1.216181e-04, 6.988306e-06, -3.062335e-07),
    9: (-0.01961243, 2.520287e-04, 6.60083e-06, -3.1218e-07, 7.20531e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10001628B2/embodiment-7")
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

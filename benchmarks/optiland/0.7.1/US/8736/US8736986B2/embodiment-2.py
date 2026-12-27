"""US8736986B2/embodiment-2: miniature camera lens, 2 elements, 2.57 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.57 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.056, None),  # 1: stop
    (1.507, 0.647, (1.544, 55.9)),
    (-7.407, 0.673, None),
    (10.972, 0.987, (1.64, 23.3)),
    (2.759, 0.3, None),  # 5
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.284, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.80753, -2.2441e-01, 2.5258e+00, -1.855e+01, 5.2727e+01, -4.4931e+01, 6.0882e-09, 0.0),
    3: (0.0, -1.8039e-01, -5.0889e-01, 8.8276e-01, -9.2141e-01, -1.1009e+00, 9.4253e-09, 0.0),
    4: (0.0, -5.1489e-01, -2.6634e-01, 7.4862e+00, -4.3816e+01, 9.6115e+01, -7.8405e+01, -2.5782e+00),
    5: (0.64531, -2.0233e-01, 1.4108e-01, -1.9887e-01, 1.564e-01, -6.2126e-02, 7.8267e-03, 8.7391e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736986B2/embodiment-2")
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

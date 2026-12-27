"""US10520704B2/embodiment-6: camera lens, 6 elements, 5.77 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.77 / 1.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.5, 3.0, (1.923, 18.9)),  # 1
    (3.564, 2.319, None),
    (-2.605, 0.996, (1.65, 21.5)),
    (-5.373, 0.1, None),
    (INF, 0.0, None),  # 5: stop
    (15.545, 2.097, (1.799, 42.3)),
    (-7.766, 1.612, None),
    (5.728, 2.5, (1.544, 56)),
    (42.01, 0.116, None),
    (13.421, 1.991, (1.544, 56)),  # 10
    (-2.732, 0.269, None),
    (-1.549, 0.6, (1.65, 21.5)),
    (-3.043, 2.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.9, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.79876, 5.7085e-03, 1.7303e-05, 0.0, 0.0),
    4: (-4.281, 2.3616e-03, 1.5254e-04, 0.0, 0.0),
    8: (-7.4324, 2.843e-03, -2.2979e-04, 7.0554e-06, 0.0),
    9: (93.18, -8.4612e-03, 4.8216e-04, -9.6586e-06, 0.0),
    10: (-77.506, 2.3667e-04, -3.416e-04, 5.6119e-05, -2.203e-06),
    11: (-7.7416, -1.2e-03, 3.1352e-04, -4.0596e-05, 1.7614e-06),
    12: (-4.4372, 4.7239e-03, -2.4633e-04, -2.2108e-05, 1.9907e-06),
    13: (-13.793, 1.0801e-02, -4.5033e-04, 2.8705e-06, 9.235e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520704B2/embodiment-6")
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

"""US8724239B2/embodiment-3: miniature camera lens, 3 elements, 1.33 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.33 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-6.4935, 0.24, (1.583, 30.2)),  # 1
    (81.3008, 0.141, None),
    (INF, 0.05, None),  # 3: stop
    (-43.352, 0.692, (1.53, 55.8)),
    (-0.49058, 0.05, None),  # 5
    (1.20876, 0.24, (1.607, 26.6)),
    (0.58316, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.391, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.22575e+00, -3.51642e-01, -3.96555e+00, 2.34719e+01, -8.58867e+01, 8.66176e+01, 0.0),
    2: (-1.0, 3.33711e+00, -6.41164e-01, 5.09961e+01, 4.58943e+01, -2.08712e+00, 0.0, 0.0),
    4: (-1.0, 1.25278e+00, -6.24923e-01, -2.29488e+01, 4.29831e+01, -2.03117e+00, 0.0, 0.0),
    5: (-0.783817, 6.2442e-02, 1.06416e+00, -1.26835e+01, 2.50566e+01, -2.08332e+01, -2.31759e+01, 0.0),
    6: (-28.1389, -6.84838e-01, -2.3981e+00, 5.29625e+00, -1.45595e+00, -8.81483e+01, -1.0268e+01, 1.62863e+02),
    7: (-1.06371, -3.15407e+00, 1.02325e+01, -3.09869e+01, 5.71396e+01, -5.564e+01, 1.62487e+01, 8.31871e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724239B2/embodiment-3")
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

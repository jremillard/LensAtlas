"""US8451545B2/embodiment-8: miniature camera lens, 5 elements, 4.49 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.49 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.120513, 0.514, (1.548, 45.7)),  # 1
    (-6.617692, 0.05, None),
    (INF, 0.056, None),  # 3: stop
    (-28.901734, 0.322, (1.634, 23.8)),
    (2.867103, 0.571, None),  # 5
    (5.937584, 0.429, (1.544, 55.9)),
    (-18.979522, 0.873, None),
    (-8.867389, 0.973, (1.544, 55.9)),
    (-0.724964, 0.05, None),
    (-1.861135, 0.416, (1.535, 56.3)),  # 10
    (0.894534, 0.55, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.373, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.709009, -1.28709e-02, -1.78431e-02, 2.85042e-03, 1.64335e-02, -2.73584e-02, -5.97038e-03),
    2: (-17.5995, -4.90738e-02, 1.0544e-01, -3.61364e-02, -1.5618e-01, 1.38384e-01, -3.21924e-02),
    4: (-50.0, -1.5331e-01, 3.52326e-01, -3.32274e-01, 7.31004e-03, 1.47237e-01, -4.62316e-02),
    5: (4.44429, -1.73256e-01, 2.46889e-01, -2.61516e-01, 1.52674e-01, -7.44427e-02, 2.34564e-02),
    6: (-50.0, -7.59628e-02, 8.74262e-03, 3.41803e-02, -4.19148e-02, 4.02997e-02, -1.25716e-02),
    7: (20.0, -9.27772e-02, 2.61856e-02, -1.15699e-02, 1.12377e-02, 1.74124e-03, -1.53778e-04),
    8: (-2.76431, -9.25152e-02, 1.82507e-02, -2.46724e-02, 7.16742e-04, 2.76746e-03, -2.72596e-04),
    9: (-4.67299, -8.15721e-02, 2.64045e-02, -1.45054e-02, 6.83661e-04, 5.65811e-04, 4.14326e-05),
    10: (-15.8711, -6.30754e-02, 4.17828e-03, 1.98755e-03, -1.95861e-04, 1.05854e-05, -9.30753e-07),
    11: (-9.19139, -3.49447e-02, 6.33295e-03, -9.16376e-04, 1.47506e-05, 6.01923e-06, -2.45432e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8451545B2/embodiment-8")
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

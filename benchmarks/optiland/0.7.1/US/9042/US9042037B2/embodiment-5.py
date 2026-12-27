"""US9042037B2/embodiment-5: miniature camera lens, 4 elements, 2.03 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.03 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.147, None),  # 1: stop
    (1.953, 0.73, (1.514, 56.8)),
    (-2.295, 0.309, None),
    (-0.463, 0.219, (1.639, 23.5)),
    (-0.534, 0.05, None),  # 5
    (100.0, 0.663, (1.535, 55.7)),
    (-0.701, 0.129, None),
    (-1.748, 0.25, (1.639, 23.5)),
    (1.198, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.149, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.1229, 2.326e-02, -4.1825e-02, -1.0872e+00, 1.303e+00, 3.0086e+00, -1.5222e+01, -3.1123e-01),
    3: (6.7015, -1.3349e-01, -1.752e-01, -2.9626e-02, -9.5521e-01, -8.4179e-01, 2.9528e+00, -1.1756e+00),
    4: (-1.8529, 4.4275e-02, -3.1466e-01, -1.8184e+00, 6.1054e+00, -7.9656e+00, 5.9807e-01, 5.2618e+00),
    5: (-2.0679, 8.2073e-01, -2.2808e+00, 2.2103e+00, 2.5297e-01, -1.2107e+00, -3.754e-01, 6.3727e-01),
    6: (-27.975, 7.8629e-01, -1.9165e+00, 3.8898e+00, -6.6294e+00, 7.4159e+00, -4.6871e+00, 1.228e+00),
    7: (-3.3468, 3.1592e-01, 1.3736e+00, -3.8762e+00, 3.6345e+00, -1.0688e+00, -4.708e-01, 2.869e-01),
    8: (-9.8833, 1.4817e+00, -3.5905e+00, 4.6336e+00, -4.0402e+00, 1.852e+00, -2.3855e-01, -4.5854e-02),
    9: (-0.50799, 1.1961e-01, -9.7951e-01, 1.2321e+00, -9.0578e-01, 3.9754e-01, -9.4972e-02, 9.3962e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9042037B2/embodiment-5")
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

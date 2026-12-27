"""US8982483B2/embodiment-3: miniature camera lens, 4 elements, 4.41 mm, f/2.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.41 / 2.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.64471, 0.66, (1.544, 55.9)),  # 1
    (13.4771, 0.03, None),
    (INF, 0.183, None),  # 3: stop
    (-3.0142, 0.362, (1.633, 23.4)),
    (-9.2593, 1.047, None),  # 5
    (12.2549, 0.755, (1.544, 55.9)),
    (-2.32252, 0.783, None),
    (-0.51191, 0.35, (1.53, 55.8)),
    (-0.77151, 0.3, None),
    (INF, 0.2, (1.516, 64.1)),  # 10
    (INF, 0.487, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.416658, 3.24472e-02, -2.8345e-02, 4.22812e-02, 3.66356e-02, -5.2792e-02),
    2: (-13.2537, -1.09285e-02, -6.76472e-02, 1.1531e-01, -1.33886e-01, -1.41611e-03),
    4: (11.5755, 1.4581e-02, 1.70327e-01, -3.26067e-01, 3.56218e-01, -5.18087e-04),
    5: (34.6475, 4.12377e-02, 2.3088e-02, 8.42943e-03, -5.99071e-03, 7.68091e-03),
    6: (6.02055, -5.9723e-02, -3.27261e-03, -4.69127e-03, 2.73767e-04, -7.50415e-04),
    7: (0.95715, -5.51631e-02, -1.06461e-02, 2.10422e-02, -5.48755e-03, 1.35302e-03),
    8: (-1.45772, 2.05557e-02, 1.49015e-02, 3.54236e-03, -2.26692e-03, 2.38317e-04),
    9: (-2.0177, 1.21808e-01, -3.04517e-02, 6.93535e-04, 4.70054e-04, -3.97141e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8982483B2/embodiment-3")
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

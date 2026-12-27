"""US10310230B2/embodiment-5: camera lens, 5 elements, 11.01 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.01 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.329, None),  # 1: stop
    (3.919, 2.2, (1.545, 56.1)),
    (-4.231, 0.129, None),
    (-3.116, 0.23, (1.614, 26)),
    (7.293, 0.641, None),  # 5
    (3.378, 0.483, (1.671, 19.3)),
    (3.105, 0.414, None),
    (INF, -0.303, None),
    (3.932, 1.798, (1.661, 20.3)),
    (-451.671, 0.619, None),  # 10
    (-138.559, 0.626, (1.614, 26)),
    (5.021, 1.26, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.888, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.38629, -1.7738e-03, 3.9844e-04, -3.0914e-04, 5.9167e-05, -8.6203e-06, 0.0, 0.0),
    3: (-7.2927, 7.2351e-03, 8.0146e-03, -1.3651e-02, 6.5039e-03, -1.4753e-03, 1.3463e-04, 0.0),
    4: (-1.937, 3.7326e-02, -1.154e-02, 4.2187e-04, 4.6932e-04, 1.9023e-04, -1.783e-04, 3.0571e-05),
    5: (-4.2233, -6.8981e-03, -1.1048e-02, 1.7635e-02, -1.006e-02, 3.7263e-03, -8.9241e-04, 9.6825e-05),
    6: (-7.2439, -3.6793e-02, 3.7108e-03, 6.4597e-03, -1.7412e-03, 9.6069e-05, 9.6253e-06, 0.0),
    7: (-0.35029, -9.0544e-02, 9.434e-02, -6.4501e-02, 2.4614e-02, -4.6211e-03, 3.3216e-04, 0.0),
    9: (1.5471, -4.3639e-02, 8.4042e-02, -6.4106e-02, 2.4129e-02, -4.5316e-03, 3.3528e-04, 0.0),
    10: (50.0, -3.4595e-03, 2.0594e-02, -1.0794e-02, 3.9613e-03, -1.0495e-03, 1.8277e-04, 0.0),
    11: (50.0, -7.7822e-02, 3.2145e-02, -1.0568e-02, 1.6093e-03, 7.467e-05, 0.0, 0.0),
    12: (4.8264, -6.9243e-02, 2.4434e-02, -8.6822e-03, 1.8208e-03, -1.7601e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310230B2/embodiment-5")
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

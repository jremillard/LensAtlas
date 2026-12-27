"""US10545315B2/embodiment-5: camera lens, 5 elements, 10.63 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.63 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.822, None),  # 1: stop
    (2.777, 1.46, (1.545, 56.1)),
    (-56.414, 0.163, None),
    (-12.212, 0.35, (1.65, 21.5)),
    (6.857, 1.104, None),  # 5
    (7.505, 1.147, (1.661, 20.3)),
    (-8.063, 0.152, None),
    (-4.297, 0.35, (1.65, 21.5)),
    (-29.279, 1.368, None),
    (-2.945, 0.353, (1.544, 56)),  # 10
    (-6.183, 0.2, None),
    (INF, 1.21, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.67, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.10085, -1.6373e-03, -2.5578e-04, 2.1467e-04, -2.1877e-04, 6.71e-05, -7.9093e-06, 0.0),
    3: (-88.285, 1.5529e-02, -1.4081e-02, 5.6798e-03, -9.1757e-04, -3.0022e-05, 1.4775e-05, 0.0),
    4: (18.008, 4.9104e-02, -3.4273e-02, 1.5477e-02, -3.4125e-03, 1.9087e-04, 2.2587e-05, 0.0),
    5: (-12.653, 4.4573e-02, -1.88e-02, 4.5619e-03, 2.2085e-03, -1.598e-03, 2.5802e-04, 0.0),
    6: (-12.999, -1.269e-02, -2.0317e-03, -4.7841e-03, 4.4446e-03, -1.7841e-03, 2.4215e-04, 0.0),
    7: (-14.014, -4.7043e-02, -8.2687e-03, 2.2468e-02, -1.273e-02, 3.1254e-03, -2.932e-04, 0.0),
    8: (-35.382, 4.8117e-02, 5.0751e-03, -5.2636e-02, 6.4163e-02, -3.7305e-02, 1.07e-02, -1.2133e-03),
    9: (40.736, 1.4355e-01, -6.7256e-03, -7.5732e-02, 9.4516e-02, -5.8658e-02, 1.8878e-02, -2.4621e-03),
    10: (1.309, 1.8383e-02, -6.5361e-03, -8.159e-03, 9.8842e-03, -4.9333e-03, 1.204e-03, -1.2283e-04),
    11: (9.6966, 3.7337e-03, -1.1946e-02, 5.7353e-03, -2.8746e-03, 1.1103e-03, -2.5463e-04, 2.3203e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10545315B2/embodiment-5")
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

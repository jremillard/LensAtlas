"""US9638894B2/embodiment-5: miniature camera lens, 5 elements, 4.44 mm, f/2.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.44 / 2.37

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.636, 0.736, (1.544, 55.9)),  # 1
    (7.43, 0.057, None),
    (INF, 0.064, None),  # 3: stop
    (4.535, 0.25, (1.65, 21.4)),
    (2.515, 0.372, None),  # 5
    (14.889, 0.798, (1.544, 55.9)),
    (-131.347, 0.388, None),
    (61.904, 0.795, (1.65, 21.4)),
    (37.514, 0.091, None),
    (2.859, 0.788, (1.633, 23.4)),  # 10
    (1.851, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.318, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.013922, 6.1365e-03, -2.9344e-02, 8.6246e-02, -1.2254e-01, 8.6418e-02, -2.4742e-02, 0.0),
    2: (-90.0, -6.0382e-02, 1.1472e-01, -1.614e-01, 1.9222e-01, -1.6226e-01, 5.8293e-02, 0.0),
    4: (-62.7, -9.2679e-02, 1.2098e-01, -2.3306e-02, -3.5624e-02, -2.8225e-02, 4.6216e-02, 0.0),
    5: (-25.491, 8.9094e-02, -1.3154e-01, 3.8442e-01, -4.7473e-01, 2.7227e-01, -4.0433e-02, 0.0),
    6: (-1.0, -5.2575e-02, -2.1127e-02, 1.1428e-01, -2.5091e-01, 2.4059e-01, -9.6054e-02, 0.0),
    7: (-90.0, -4.371e-02, -1.9523e-02, -7.6674e-03, 2.6962e-02, -3.2873e-02, 1.7442e-02, -3.6771e-03),
    8: (-68.947, 2.988e-02, -9.1345e-02, 8.0991e-02, -7.7617e-02, 4.6136e-02, -1.8109e-02, 3.1021e-03),
    9: (-18.066, -7.3865e-02, 6.1746e-02, -3.2674e-02, 8.4208e-03, -1.0178e-03, 4.6948e-05, 0.0),
    10: (-1.762, -2.4024e-01, 9.6558e-02, -1.8147e-02, 1.4367e-03, 3.3382e-05, -1.2798e-05, 5.8295e-07),
    11: (-1.0532, -1.6791e-01, 6.5983e-02, -2.0324e-02, 4.1506e-03, -5.1217e-04, 3.4427e-05, -9.6793e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9638894B2/embodiment-5")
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

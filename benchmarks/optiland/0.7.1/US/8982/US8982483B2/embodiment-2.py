"""US8982483B2/embodiment-2: miniature camera lens, 4 elements, 4.54 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.54 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.225, None),  # 1: stop
    (1.52318, 0.6, (1.53, 55.8)),
    (9.1743, 0.241, None),
    (-3.5229, 0.557, (1.633, 23.4)),
    (-19.2308, 0.807, None),  # 5
    (9.2456, 0.81, (1.544, 55.9)),
    (-2.48029, 0.782, None),
    (-0.54342, 0.35, (1.53, 55.8)),
    (-0.88894, 0.3, None),
    (INF, 0.2, (1.516, 64.1)),  # 10
    (INF, 0.499, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.541267, 2.79529e-02, 5.4016e-03, 4.11123e-02, -4.74664e-02, 1.59605e-03),
    3: (-17.9395, -3.4571e-02, -5.87117e-02, 8.9309e-02, -1.6899e-01, -1.41694e-03),
    4: (10.677, -4.86287e-02, -3.65322e-02, 1.40625e-01, -1.67385e-01, -5.18903e-04),
    5: (179.481, -1.2102e-02, 4.33628e-02, -6.60412e-03, 2.57722e-02, -1.72299e-05),
    6: (-20.0, -5.23345e-02, -1.30897e-02, 7.5402e-04, -4.44574e-03, 1.09749e-03),
    7: (0.764142, -3.57901e-02, -1.93007e-02, 1.96426e-02, -6.48706e-03, 1.12394e-03),
    8: (-1.5792, 1.18216e-02, 8.60935e-03, 3.5389e-03, -2.10258e-03, 2.56223e-04),
    9: (-2.50088, 9.32042e-02, -2.18315e-02, 1.37442e-05, 4.37451e-04, -3.86123e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8982483B2/embodiment-2")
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

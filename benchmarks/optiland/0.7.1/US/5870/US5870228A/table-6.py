"""US5870228A/table-6: projection lens, 6 elements, 16.699 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 1616.6
STOP = 6
EPD = 16.699 / 3

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.4941e-07, -1.6298e-10, 9.7911e-14, 4.6897e-18, -1.2743e-20, 2.1836e-24),
    2: (-0.9, 9.2188e-07, 3.5505e-10, -3.3822e-13, 5.5051e-16, 3.0208e-19, -1.933e-22),
    11: (-1.4, 1.5012e-06, -4.0662e-09, 1.4997e-11, -7.765e-15, -5.8554e-17, 8.224e-20),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (292.8219, 9.0, (1.491756, 57.44)),  # 1
    (28.1642, 120.2437, None),
    (-266.8324, 3.0, (1.713, 53.938853)),
    (33.2578, 9.5, (1.688931, 31.158857)),
    (-259.6141, 53.16168, None),  # 5
    (INF, 42.0, None),  # 6: stop
    (519.0042, 9.5, (1.487489, 70.441164)),
    (-47.2408, 3.16, (1.80518, 25.43)),
    (-131.0132, 5.87579, None),
    (72.7138, 10.13644, (1.487489, 70.441164)),  # 10
    (-56.1142, 10.0, None),
    (INF, 102.5, (1.5168, 64.17)),
    (INF, 3.0, (1.50847, 61.19)),
    (INF, 1.02121, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5870228A/table-6")
    lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light from the object point on the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

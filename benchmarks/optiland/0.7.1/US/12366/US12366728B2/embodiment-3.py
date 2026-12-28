"""US12366728B2/embodiment-3: wide-angle lens, 5 elements, 1.255 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 1000.0
STOP = 5
EPD = 1.255 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.098, 0.35, (1.536, 54.958)),  # 1
    (0.729, 0.338, None),
    (0.995, 0.569, (1.661, 20.37)),
    (1.643, 0.231, None),
    (INF, 0.016, None),  # 5: stop
    (3.043, 0.844, (1.535, 55.74)),
    (-0.9, 0.05, None),
    (-2.173, 0.348, (1.661, 20.4)),
    (13.171, 0.388, None),
    (0.794, 0.796, (1.537, 54.3)),  # 10
    (1.695, 0.323, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.385, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (19.01, 1.504e-01, -2.572e-01, 2.756e-01, -1.881e-01, 8.579e-02, -2.606e-02, 5.049e-03, -5.609e-04, 2.684e-05),
    2: (-1.284, 2.757e-01, 7.254e-01, -1.19e+01, 5.319e+01, -1.408e+02, 2.481e+02, -2.816e+02, 1.847e+02, -5.272e+01),
    3: (0.06347, -5.91e-02, 6.562e-01, -1.229e+01, 8.455e+01, -3.196e+02, 7.428e+02, -1.056e+03, 8.477e+02, -2.966e+02),
    4: (5.912, -2.462e-01, 1.667e+01, -3.256e+02, 3.974e+03, -3.028e+04, 1.453e+05, -4.264e+05, 6.989e+05, -4.91e+05),
    6: (0.7007, 3.396e-01, -1.55e+01, 3.986e+02, -6.023e+03, 5.539e+04, -3.157e+05, 1.085e+06, -2.046e+06, 1.613e+06),
    7: (0.2152, -4.204e-01, 1.866e+00, 2.95e+01, -4.581e+02, 2.673e+03, -8.563e+03, 1.593e+04, -1.619e+04, 6.975e+03),
    8: (-4.115, -1.402e+00, 1.118e+01, -6.308e+01, 2.102e+02, -4.914e+02, 8.965e+02, -1.319e+03, 1.345e+03, -6.351e+02),
    9: (71.85, -1.516e+00, 7.689e+00, -3.323e+01, 1.075e+02, -2.443e+02, 3.7e+02, -3.516e+02, 1.889e+02, -4.358e+01),
    10: (-4.278, -1.589e-01, 2.061e-01, -3.011e-01, 3.911e-01, -4.025e-01, 2.836e-01, -1.255e-01, 3.082e-02, -3.151e-03),
    11: (-8.525, -1.76e-01, 2.251e-01, -2.583e-01, 2.06e-01, -1.028e-01, 2.841e-02, -3.25e-03, -1.681e-04, 5.382e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12366728B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

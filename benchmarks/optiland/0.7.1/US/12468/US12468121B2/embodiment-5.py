"""US12468121B2/embodiment-5: wide-angle lens, 6 elements, 2.6 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 2.6 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.085, None),  # 1: stop
    (2.0133, 0.311, (1.545, 56.1)),
    (4.354, 0.06, None),
    (INF, 0.158, None),
    (-50.2702, 0.232, (1.686, 18.4)),  # 5
    (7.4248, -0.033, None),
    (INF, 0.106, None),
    (3.5976, 0.731, (1.544, 56)),
    (-2.2754, 0.297, None),
    (-0.6891, 0.257, (1.686, 18.4)),  # 10
    (-1.2929, 0.02, None),
    (2.4423, 0.381, (1.562, 44.6)),
    (-2.7909, 0.02, None),
    (0.7548, 0.28, (1.562, 44.6)),
    (0.5683, 0.7, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.506, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-4.73647, 3.72054067e-02, -8.54053571e-02, 5.3022455e-02, -2.71059963e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (3.17736, -1.23960555e-01, -1.2363176e-01, -9.7981932e-02, -2.63090516e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (45.0876, -3.08213933e-01, 2.14010681e-01, -1.09658429e+00, 2.15952735e+00, -1.71217157e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-71.5767, -4.19535755e-01, 5.13736711e-01, -1.03323511e+00, 1.75480082e+00, -1.09189339e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-90.0, -7.25164326e-02, -1.6342076e-01, 3.63464889e-01, -1.97841745e-01, -7.43294234e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.333924, -1.60520538e-01, -4.81239288e-02, 8.24555986e-01, -2.17239743e+00, 2.59286983e+00, -1.4700746e+00, 3.17487419e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.01181, 6.00302161e-02, -1.07372917e+00, 6.1788221e+00, -1.60172309e+01, 2.41330262e+01, -2.28036733e+01, 1.43063202e+01, -6.15043966e+00, 1.72087569e+00, -2.37153422e-01, 0.0, 0.0, 0.0, 0.0),
    11: (-0.589631, -3.33775802e-01, 5.19491875e-01, -2.09654778e-01, -2.36035987e-01, 3.67941747e-01, -1.72353389e-01, 2.71049429e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-3.17787, -1.49461191e-02, 4.21453144e-01, -1.03158216e+00, 1.1915038e+00, -8.22960616e-01, 3.59076156e-01, -1.00275735e-01, 1.75106245e-02, -1.75163968e-03, 7.6843972e-05, 0.0, 0.0, 0.0, 0.0),
    13: (-90.0, 1.75841645e-01, 6.12222388e-01, -1.9551732e+00, 2.59585943e+00, -2.10738905e+00, 1.15325621e+00, -4.38505024e-01, 1.15914453e-01, -2.08594064e-02, 2.43370491e-03, -1.65818852e-04, 5.00481251e-06, 0.0, 0.0),
    14: (-3.51083, 1.53799265e-01, -9.33367041e-01, 1.61281051e+00, -1.92188981e+00, 1.54838272e+00, -8.25339644e-01, 2.94047914e-01, -7.0622446e-02, 1.13200184e-02, -1.15626982e-03, 6.52766138e-05, -8.65136557e-07, -1.03390414e-07, 4.24389264e-09),
    15: (-1.96932, -2.10667574e-01, -2.13848012e-02, 1.91924913e-01, -2.36576678e-01, 1.81488817e-01, -9.62526996e-02, 3.60854952e-02, -9.61000871e-03, 1.80385791e-03, -2.32934208e-04, 1.96644983e-05, -9.75644494e-07, 2.15401179e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12468121B2/embodiment-5")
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

"""US9784945B1/embodiment-9: wide-angle lens, 4 elements, 2.67 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.67 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (75.784, 0.361, (1.505, 56.5)),  # 1
    (2.687, 1.624, None),
    (INF, -0.003, None),  # 3: stop
    (4.106, 0.88, (1.505, 56.5)),
    (-2.576, 0.891, None),  # 5
    (-14.522, 0.381, (1.631, 21.4)),
    (-3.473, 0.847, None),
    (2.88, 0.669, (1.619, 23.5)),
    (1.987, 0.515, None),
    (INF, 0.515, (1.51, 64.2)),  # 10
    (INF, 0.52, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (14.719, 1.7011e-01, -9.587e-02, 4.7431e-02, -1.5726e-02, 2.6518e-03, -1.7633e-04),
    2: (0.88049, 2.2489e-01, -4.1515e-02, -3.13e-02, 8.2942e-02, -4.617e-02, 6.1023e-03),
    4: (-35.473, 3.3659e-02, -5.936e-02, -3.733e-02, 1.2144e-01, -1.4767e-01, 3.6411e-02),
    5: (3.7296, 1.6977e-03, -1.782e-02, 1.8878e-02, -2.3758e-02, 1.3256e-02, -3.294e-03),
    6: (77.59, 2.1931e-03, -1.329e-02, -2.0045e-03, 3.8561e-03, -1.7587e-03, 3.0152e-04),
    7: (-1.0436, -8.1103e-03, 5.583e-03, -5.995e-03, 2.6738e-03, 5.5679e-04, -2.5467e-04),
    8: (-1.069, -9.4425e-02, 9.8673e-03, -1.2385e-02, 7.5539e-03, -1.5817e-03, 1.115e-04),
    9: (-0.4925, -7.5909e-02, 1.2564e-03, 2.9182e-03, -9.3643e-04, 1.2524e-04, -6.7578e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9784945B1/embodiment-9")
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

"""US12078787B2/embodiment-3: telephoto lens, 5 elements, 21.26 mm, f/3.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 21.26 / 3.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.105, 0.952, (1.545, 56.1)),  # 1
    (-35.863, 0.08, None),
    (9.675, 1.051, (1.544, 56)),
    (-24.238, 0.03, None),
    (INF, 0.272, None),  # 5: stop
    (-27.457, 1.516, (1.566, 37.4)),
    (4.883, 2.0, None),
    (-4.475, 1.049, (1.566, 37.4)),
    (-3.202, 0.327, None),
    (-59.329, 2.1, (1.686, 18.4)),  # 10
    (40.205, 12.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.809, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.2743, -4.931e-04, 1.2912e-04, -2.122e-05, 1.5949e-06, -5.5157e-08, 1.1914e-09),
    2: (50.0, -1.6722e-04, 2.0184e-05, -9.3803e-06, 1.1614e-06, -4.9532e-08, 1.1524e-09),
    3: (-7.5906, 3.0743e-04, -1.3268e-04, 3.5373e-05, -3.9217e-06, 1.8524e-07, -4.7763e-09),
    4: (-12.524, -3.4351e-03, 1.4005e-03, -2.1514e-04, 1.5822e-05, -5.9594e-07, 8.4187e-09),
    6: (46.676, -3.4842e-03, 1.6773e-03, -3.5944e-04, 3.7255e-05, -1.8881e-06, 3.7745e-08),
    7: (-0.52456, -2.5944e-04, -3.095e-05, -1.0988e-04, 2.1685e-05, -1.278e-06, 1.871e-08),
    8: (-0.12527, 8.8542e-03, -5.2381e-04, 1.0249e-04, -1.6088e-05, 1.4271e-06, -4.6454e-08),
    9: (-2.2704, 2.1992e-03, -3.7652e-04, 8.138e-05, -1.4495e-05, 1.1112e-06, -2.974e-08),
    10: (-50.0, -7.732e-04, -1.2503e-04, 2.0203e-05, -8.8079e-06, 9.5863e-07, -3.3054e-08),
    11: (92.549, -4.2763e-03, 4.9828e-04, -7.07e-05, 5.5635e-06, -2.1361e-07, 2.8652e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12078787B2/embodiment-3")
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

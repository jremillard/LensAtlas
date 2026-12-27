"""US9557534B1/embodiment-4: wide-angle lens, 6 elements, 3.86 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.86 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.467, 0.469, (1.544, 55.9)),  # 1
    (1.904, 1.631, None),
    (-7.85, 1.455, (1.535, 55.7)),
    (-4.289, 0.211, None),
    (INF, -0.161, None),  # 5: stop
    (3.337, 1.658, (1.535, 55.7)),
    (-2.025, 0.05, None),
    (-49.206, 0.46, (1.639, 23.5)),
    (2.33, 0.468, None),
    (-21.809, 0.881, (1.544, 55.9)),  # 10
    (-2.95, 1.436, None),
    (-3.588, 0.45, (1.544, 55.9)),
    (7.718, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.391, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.76, -5.9821e-03, -7.8636e-04, 9.1469e-05, -1.9732e-06, 0.0, 0.0, 0.0),
    2: (-0.75543, 3.7421e-03, -1.5065e-04, -3.288e-04, 2.01e-04, -5.1136e-05, 0.0, 0.0),
    3: (-74.048, -2.5007e-02, 6.4738e-03, -3.0693e-03, 6.5986e-04, -4.2494e-05, 0.0, 0.0),
    4: (-5.8072, -1.3146e-02, 4.1478e-04, 1.0059e-03, -2.9559e-04, 9.1128e-05, 0.0, 0.0),
    6: (1.0322, -9.0744e-03, -1.6976e-03, -4.7807e-03, 3.3713e-03, -1.6924e-03, 0.0, 0.0),
    7: (-0.43223, 5.1871e-02, -5.2611e-02, 2.8539e-02, -9.8597e-03, 1.32e-03, 0.0, 0.0),
    8: (-71.058, -5.4942e-02, 2.6904e-02, -3.4342e-02, 2.4995e-02, -9.6867e-03, 1.5913e-03, 0.0),
    9: (-11.542, 6.808e-03, 5.5222e-03, -7.1324e-03, 4.4178e-03, -1.3392e-03, 1.6767e-04, 0.0),
    10: (54.872, -4.9272e-03, 7.8068e-03, -2.7051e-03, 7.5006e-04, -4.302e-05, -1.9097e-05, 0.0),
    11: (0.099916, 9.7236e-03, -2.1689e-03, 3.3493e-03, -1.589e-03, 4.8604e-04, -5.476e-05, 0.0),
    12: (-0.021374, -7.0814e-03, 2.6686e-04, 9.8391e-04, -3.3637e-04, 5.7637e-05, -4.6995e-06, 1.4539e-07),
    13: (-57.462, -5.9767e-03, -2.0385e-03, 8.9426e-04, -1.9474e-04, 2.2627e-05, -1.3887e-06, 3.6075e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557534B1/embodiment-4")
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

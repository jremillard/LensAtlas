"""US11372204B2/embodiment-4: miniature camera lens, 6 elements, 7.47 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.47 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.9, None),  # 1: stop
    (1.871, 1.527, (1.545, 56.1)),
    (-10.327, 0.154, None),
    (-24.253, 0.21, (1.669, 19.5)),
    (4.793, 0.899, None),  # 5
    (-5.61, 0.23, (1.669, 19.5)),
    (-21.251, 0.373, None),
    (-4.765, 0.24, (1.669, 19.5)),
    (-2.756, 0.073, None),
    (-2.18, 0.25, (1.544, 56)),  # 10
    (44.117, 0.83, None),
    (-4.001, 0.78, (1.66, 20.4)),
    (-3.186, 0.217, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.487, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.22178, -2.7574e-03, 4.7826e-03, -4.6271e-03, 2.0615e-03, -4.1632e-04, 0.0, 0.0),
    3: (27.081, 5.511e-02, -5.1929e-02, 2.4863e-02, -6.0959e-03, 6.1482e-04, 0.0, 0.0),
    4: (-14.721, 1.069e-01, -1.1998e-01, 2.7101e-02, 3.3503e-02, -2.1403e-02, 3.8079e-03, 0.0),
    5: (-19.031, 1.0162e-01, -7.1727e-02, -5.237e-02, 1.104e-01, -5.4378e-02, 8.4099e-03, 0.0),
    6: (18.436, 1.9488e-01, -4.4289e-01, 5.5522e-01, -9.0423e-01, 1.2949e+00, -1.1512e+00, 4.0754e-01),
    7: (90.0, 2.4316e-01, -6.5093e-01, 7.1475e-01, -8.0633e-01, 5.8255e-01, -2.168e-01, 3.9168e-02),
    8: (4.161, 2.1707e-01, -2.0307e+00, 6.535e+00, -1.5702e+01, 2.1154e+01, -1.386e+01, 3.4891e+00),
    9: (-84.948, -1.3551e-01, -8.5844e-01, 2.8855e+00, -4.7694e+00, 4.5527e+00, -2.1231e+00, 3.5528e-01),
    10: (-32.635, -2.3694e-01, -4.095e-01, 2.6169e+00, -4.0129e+00, 2.6771e+00, -7.0132e-01, 2.1885e-02),
    11: (-59.564, -5.6532e-02, 2.5291e-01, -4.2967e-01, 3.969e-01, -2.2518e-01, 7.4158e-02, -1.0881e-02),
    12: (-37.67, -5.0018e-02, 1.0129e-01, -1.0867e-01, 6.1516e-02, -1.963e-02, 3.428e-03, -2.5344e-04),
    13: (-7.1773, -3.7371e-02, 3.0433e-02, -1.7714e-02, -4.6926e-04, 3.2792e-03, -1.0733e-03, 1.1577e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11372204B2/embodiment-4")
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

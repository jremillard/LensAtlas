"""US9335511B2/embodiment-1: miniature camera lens, 5 elements, 4.12 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.12 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.381, 0.63, (1.544, 56.1)),  # 1: stop
    (8.924, 0.09, None),
    (4.656, 0.3, (1.632, 23.4)),
    (1.988, 0.37, None),
    (-6.107, 0.37, (1.544, 56.1)),  # 5
    (-2.683, 0.42, None),
    (-1.294, 0.44, (1.635, 24)),
    (-1.591, 0.1, None),
    (2.674, 0.86, (1.544, 56.1)),
    (1.684, 0.18, None),  # 10
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.71, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.1857, 8.822e-03, 2.769e-02, -5.482e-02, 6.735e-02, -2.65e-03, -3.576e-02),
    2: (0.0, -1.533e-01, 3.258e-01, -4.407e-01, 3.643e-01, -1.995e-01, 0.0),
    3: (0.0, -2.557e-01, 4.932e-01, -5.532e-01, 3.437e-01, -1.596e-01, 0.0),
    4: (3.39, -1.678e-01, 2.501e-01, -1.168e-01, -1.009e-01, 7.702e-02, 0.0),
    5: (0.0, -1.242e-01, 3.027e-02, 5.238e-02, 1.532e-01, -1.558e-01, -3.302e-02),
    6: (0.0, -4.577e-02, -2.435e-02, 9.005e-02, 8.243e-02, -1.06e-01, 1.767e-02),
    7: (-7.75, -1.172e-01, 2.44e-02, 3.182e-02, 1.992e-02, -4.579e-02, 1.49e-02),
    8: (-7.074, -1.305e-01, 6.054e-02, 5.414e-03, -6.086e-03, -1.476e-03, 6.415e-04),
    9: (-17.56, -1.81e-01, 8.834e-02, -1.984e-02, 2.252e-03, -1.045e-04, 0.0),
    10: (-8.176, -6.832e-02, 1.848e-02, -3.813e-03, 4.408e-04, -1.997e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335511B2/embodiment-1")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 10, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[9:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

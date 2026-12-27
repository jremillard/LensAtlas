"""US9429735B2/embodiment-4: camera lens, 4 elements, 6.25 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.25 / 2.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.228, None),  # 1: stop
    (4.787, 2.05, (1.517, 64.2)),
    (-11.297, 0.788, None),
    (20.234, 1.455, (1.639, 23.5)),
    (3.084, 0.408, None),  # 5
    (35.188, 2.241, (1.544, 55.9)),
    (-1.256, 0.07, None),
    (3.672, 0.621, (1.544, 55.9)),
    (1.02, 1.0, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.2, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.397, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, -1.874e-02, 1.594e-03, -4.7199e-04, 1.6822e-04, -1.0114e-04, 1.7923e-05),
    5: (-4.3141, -1.4583e-02, -1.2602e-03, 9.0984e-04, -3.0858e-04, 6.3426e-05, -3.6827e-06),
    6: (-1.0, -5.7545e-03, -6.4295e-03, 1.6472e-03, 1.6863e-04, -4.1942e-05, 1.1189e-06),
    7: (-4.0316, -2.7674e-02, 4.4232e-03, -5.4864e-04, 6.9855e-05, 4.8881e-06, -3.382e-07),
    8: (-33.965, -1.768e-02, -5.4794e-03, 2.5479e-03, -3.9164e-04, 7.8402e-06, 0.0),
    9: (-4.7844, -3.9461e-02, 5.0875e-03, -5.7708e-04, 9.6198e-06, 8.9643e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9429735B2/embodiment-4")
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
out["bf"] = paraxial_focus(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

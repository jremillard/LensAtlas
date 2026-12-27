"""US10302916B2/embodiment-2: miniature camera lens, 4 elements, 3.37 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.37 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.151, None),  # 1: stop
    (2.876, 0.84, (1.544, 55.9)),
    (-8.196, 0.089, None),
    (INF, 0.326, None),
    (-7.058, 0.29, (1.671, 19.5)),  # 5
    (-236.977, 0.551, None),
    (-0.995, 0.515, (1.544, 55.9)),
    (-1.163, -0.487, None),
    (INF, 0.522, None),
    (1.261, 0.908, (1.544, 55.9)),  # 10
    (1.461, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.345, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.0135, 3.9439e-02, -3.5466e-02, -5.0579e-03, 1.5939e-02, -1.0609e-02, 0.0, 0.0),
    3: (1.4874, -2.1196e-02, -4.9379e-02, 2.4276e-02, -9.8459e-03, 1.0371e-03, 0.0, 0.0),
    5: (-1.9209, 6.1921e-02, -3.087e-01, 3.6381e-01, -3.0144e-01, 1.3683e-01, -2.2936e-02, 0.0),
    6: (-90.0, 1.2207e-01, -2.1158e-01, 9.7946e-02, 5.6216e-02, -1.114e-01, 5.6085e-02, -9.2753e-03),
    7: (-0.99543, 5.2059e-01, -7.2529e-01, 6.4258e-01, -3.1645e-01, 8.5507e-02, -1.0326e-02, 1.6439e-04),
    8: (-0.54461, 1.6714e-01, -3.3943e-01, 5.5232e-01, -5.5717e-01, 3.3665e-01, -1.011e-01, 1.1588e-02),
    10: (-1.7408, -1.5583e-01, 8.7896e-02, -3.2296e-02, 6.1372e-03, -1.0498e-05, -1.7895e-04, 1.8397e-05),
    11: (-1.5548, -1.3597e-01, 6.5613e-02, -2.6366e-02, 6.8237e-03, -9.6876e-04, 6.2172e-05, -1.1876e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10302916B2/embodiment-2")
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

"""US9036274B2/embodiment-2: miniature camera lens, 5 elements, 2 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.946, 0.319, (1.544, 55.9)),  # 1
    (6.644, 0.011, None),
    (INF, 0.138, None),  # 3: stop
    (1.3, 0.22, (1.65, 21.4)),
    (1.152, 0.177, None),  # 5
    (-36.557, 0.697, (1.544, 55.9)),
    (-0.638, 0.081, None),
    (-0.433, 0.24, (1.65, 21.4)),
    (-0.667, 0.152, None),
    (0.71, 0.314, (1.544, 55.9)),  # 10
    (0.52, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.196, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.7405, -6.578e-02, 2.8078e-01, -1.8591e+00, 4.2533e+00, -6.0522e+00, 8.1114e-02, 0.0),
    2: (-15.937, -6.7099e-01, 1.2e+00, -1.6537e+00, -3.2367e+00, 6.5976e+00, -1.452e-01, 0.0),
    4: (-10.439, -6.8261e-01, -5.5212e-01, 1.638e+00, -3.9696e+00, 1.085e+00, 1.5401e-01, 0.0),
    5: (-2.8899, -7.5765e-01, -8.4276e-02, 7.769e-01, -3.3446e-02, -2.3421e+00, 9.7944e-01, 0.0),
    6: (-20.0, -1.8278e-01, -2.4017e-01, -1.0705e+00, 2.8154e+00, 2.7789e+00, -7.9853e+00, -1.9312e+00),
    7: (-0.72256, 2.0621e-01, 5.9999e-02, -3.6809e-01, -4.9927e-02, 1.7225e+00, -1.5303e+00, 0.0),
    8: (-2.1607, -1.3167e-01, -7.1336e-02, 1.0755e+00, -1.8725e+00, 1.056e+00, 1.8386e+00, -1.8122e+00),
    9: (-0.89597, 6.2449e-01, -5.8496e-01, 3.1512e-01, 2.264e-01, -1.5103e-01, -3.5801e-02, 1.1147e-01),
    10: (-4.7903, -2.4986e-01, 1.3591e-02, 1.4815e-02, 3.7187e-02, -1.9278e-02, -3.1811e-03, 3.0885e-03),
    11: (-3.1116, -2.113e-01, 8.7908e-02, -3.1716e-02, 9.0786e-03, -5.7992e-03, 2.0718e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9036274B2/embodiment-2")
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

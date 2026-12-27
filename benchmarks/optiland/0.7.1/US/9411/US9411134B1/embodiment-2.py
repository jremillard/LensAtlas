"""US9411134B1/embodiment-2: miniature camera lens, 5 elements, 2.8 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.8 / 2.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.201, 0.2, (1.65, 21.4)),  # 1
    (1.041, 0.146, None),
    (INF, -0.054, None),  # 3: stop
    (1.929, 0.437, (1.544, 55.9)),
    (-2.096, 0.03, None),  # 5
    (4.864, 0.24, (1.65, 21.4)),
    (2.777, 0.449, None),
    (-1.081, 0.46, (1.65, 21.4)),
    (-1.808, 0.03, None),
    (1.232, 0.759, (1.544, 55.9)),  # 10
    (1.361, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.267, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.7191, 2.4356e-02, -3.596e-01, -8.3512e-01, 1.8677e+00, -2.0658e+00, -1.5045e-01, 8.3102e-09),
    2: (-3.1349, 1.1222e-02, -2.4664e-01, -1.1057e+00, 3.8822e-01, -5.8373e-01, -9.0052e-09, -2.5293e-09),
    4: (-10.848, 6.5947e-02, 2.0653e-01, -7.6138e-01, -1.2803e-03, 4.8181e-01, -8.9488e-01, -1.1628e-08),
    5: (-5.9976, -2.9182e-01, -7.1922e-02, 2.7711e+00, -4.654e+00, -3.7634e+00, 1.7717e+01, -1.0517e+01),
    6: (-21.138, -1.8494e-01, 9.1943e-02, 4.2805e-01, -1.3727e+00, 2.098e+00, -1.5004e+00, -1.789e-08),
    7: (-7.0093, -1.4418e-02, -2.4289e-01, -5.1237e-01, 1.2514e+00, -1.2547e+00, 1.9554e-01, -1.6422e-02),
    8: (-9.5466, -3.4265e-01, 2.5637e+00, -1.7745e+01, 6.4486e+01, -1.2838e+02, 1.2479e+02, -4.6165e+01),
    9: (-4.3462, -2.9822e-02, -7.6082e-02, -4.4137e-01, 2.6431e+00, -4.5271e+00, 3.2593e+00, -8.4909e-01),
    10: (-10.876, 5.2302e-02, -7.5463e-01, 1.4406e+00, -1.4414e+00, 8.3762e-01, -2.7213e-01, 3.7709e-02),
    11: (-1.1351, -2.3153e-01, 4.705e-02, 3.1786e-02, -3.2056e-02, 1.2242e-02, -2.348e-03, 1.7762e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9411134B1/embodiment-2")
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

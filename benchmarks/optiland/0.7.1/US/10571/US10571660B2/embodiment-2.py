"""US10571660B2/embodiment-2: wide-angle lens, 5 elements, 2.18 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.18 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.14, 0.259, (1.545, 56)),  # 1
    (19.526, -0.019, None),
    (INF, 0.271, None),  # 3: stop
    (-12.963, 0.465, (1.544, 55.9)),
    (-1.438, 0.374, None),  # 5
    (-0.395, 0.25, (1.669, 19.5)),
    (-0.556, 0.03, None),
    (1.202, 0.25, (1.669, 19.5)),
    (0.627, 0.03, None),
    (0.615, 0.527, (1.544, 56)),  # 10
    (1.77, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.0193, -3.5029e-01, 2.4744e+00, -3.3806e+01, 2.162e+02, -7.8419e+02, 1.4684e+03, -1.1088e+03),
    2: (-55.328, -2.1963e-01, -4.875e+00, 5.8692e+01, -4.3839e+02, 1.8034e+03, -3.8245e+03, 3.2696e+03),
    4: (-68.97, -3.753e-01, -2.1201e+00, 1.5606e+01, -8.5416e+01, 2.1146e+02, -2.1981e+02, 7.9455e+01),
    5: (-18.357, -1.1565e+00, 1.8765e+00, -5.2548e+00, 5.6102e+00, 5.501e-01, -3.5654e+00, 1.2957e+00),
    6: (-2.0656, -1.6136e+00, 4.8876e+00, -9.8214e+00, 1.313e+01, -9.3042e+00, 3.0607e+00, -3.6331e-01),
    7: (-1.848, -3.8343e-01, 3.7815e-01, 1.0296e+00, -2.0284e+00, 7.0802e-01, 4.4603e-01, -1.1045e-01),
    8: (-1.5852, -4.4949e-01, 7.1821e-01, -1.2837e+00, 1.4665e+00, -1.0333e+00, 3.6909e-01, -4.7929e-02),
    9: (-5.302, -7.2293e-02, -1.3331e-01, 1.5301e-01, -9.8596e-02, 3.3217e-02, -5.0713e-03, 2.6498e-04),
    10: (-4.8161, -7.8658e-02, -1.2854e-01, 1.8751e-01, -1.0365e-01, 2.8523e-02, -3.8485e-03, 2.0051e-04),
    11: (-7.7491, -4.9399e-02, 9.1664e-03, 8.9257e-03, -6.468e-03, 1.5494e-03, -1.6927e-04, 7.3464e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10571660B2/embodiment-2")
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

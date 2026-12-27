"""US10802251B2/embodiment-16: camera lens, 5 elements, 10.69 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 10.69 / 2.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 5.22, (1.517, 64.2)),  # 1
    (INF, 0.611, None),
    (INF, -0.431, None),  # 3: stop
    (3.55, 1.875, (1.545, 56)),
    (-3.761, 0.08, None),  # 5
    (-2.507, 1.13, (1.584, 28.2)),
    (17.944, 0.05, None),
    (3.547, 1.03, (1.66, 20.4)),
    (4.677, 0.044, None),
    (INF, 0.137, None),  # 10
    (12.153, 0.441, (1.66, 20.4)),
    (-10.065, 0.357, None),
    (-4.993, 0.235, (1.639, 23.5)),
    (11.694, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.2, None),
    (INF, 5.22, (1.517, 64.2)),
    (INF, 0.994, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (1.4412, -5.2345e-03, -2.5537e-03, 1.2542e-03, -6.6591e-04, 1.5396e-04, -1.6481e-05, 0.0),
    5: (-2.0084, 2.246e-02, -8.0153e-03, 3.6125e-03, -1.8841e-03, 4.2317e-04, -3.2737e-05, 0.0),
    6: (-2.0595, 5.6715e-02, -2.384e-02, 8.9829e-03, -2.7894e-03, 4.568e-04, -2.5488e-05, 0.0),
    7: (41.827, 5.6507e-02, -5.2088e-02, 1.897e-02, -1.333e-03, -8.0616e-04, 1.5334e-04, 0.0),
    8: (-0.95776, 1.0502e-02, -2.8648e-02, 7.4603e-03, 2.4487e-03, -1.3521e-03, 1.752e-04, 0.0),
    9: (4.9185, -8.9788e-02, 4.4448e-02, -1.6722e-02, 1.6559e-03, -3.9334e-04, 2.6757e-04, 0.0),
    11: (12.229, -1.1924e-01, 8.7227e-02, -7.258e-03, -2.0512e-02, 6.0102e-03, 6.3929e-04, -2.3842e-04),
    12: (-28.473, -7.8898e-02, 8.5274e-02, -1.9141e-02, -1.6152e-02, 7.7102e-03, -2.653e-04, -1.9952e-04),
    13: (-4.6562, -1.2215e-01, 1.4211e-01, -1.2374e-01, 6.123e-02, -1.8127e-02, 3.4249e-03, -3.7964e-04),
    14: (44.032, -7.8658e-02, 9.3138e-02, -9.0391e-02, 5.4653e-02, -1.9443e-02, 3.7639e-03, -3.1457e-04),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 11, 5: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10802251B2/embodiment-16")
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

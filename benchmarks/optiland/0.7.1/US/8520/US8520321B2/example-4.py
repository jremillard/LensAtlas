"""US8520321B2/example-4: miniature camera lens, 4 elements, 3.651 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.651 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.88771, 0.723, (1.535, 56.3)),
    (-3.05145, 0.04, None),
    (-6.58959, 0.484, (1.614, 25.6)),
    (2.9837, 0.527, None),  # 5
    (-4.71345, 0.766, (1.535, 56.3)),
    (-1.0542, 0.209, None),
    (10.33527, 0.51, (1.535, 56.3)),
    (1.04347, 0.27, None),
    (INF, 0.1, (1.52, 64.2)),  # 10
    (INF, 0.874, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    2: (0.1091, 0.0, -2.4998e-02, 0.0, -4.9296e-02, 0.0, 3.1757e-02, 0.0, -7.0853e-02, 0.0, 1.0541e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.94185, 0.0, -2.0688e-02, 0.0, 7.213e-03, 0.0, 2.8725e-02, 0.0, -6.9108e-02, 0.0, 9.137e-03, 0.0, 0.0, 0.0, 6.36e-03, 0.0, -9.119e-03),
    4: (1.4429, 8.902e-03, -2.4184e-02, 2.277e-03, 2.1309e-02, 4.7166e-02, 7.1178e-02, -5.9358e-02, -1.8841e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.120821, 7.997e-03, -1.4085e-02, 5.5424e-02, -2.6918e-02, -3.4678e-02, 4.6618e-02, 3.5866e-02, -2.4126e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (4.13182, -5.585e-03, 6.0008e-02, -6.8404e-02, 1.3721e-02, 8.12e-03, -1.603e-03, 9.5e-05, -7.912e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.62423, -3.088e-03, -6.5285e-02, 8.6736e-02, -1.20759e-01, 6.9687e-02, -1.497e-03, 1.2435e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-10.0, -3.0191e-02, -1.62333e-01, 7.2165e-02, -1.2087e-02, 1.6039e-02, 4.15e-04, -5.037e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-6.77948, 4.5174e-02, -2.27122e-01, 1.65611e-01, -4.2182e-02, -1.0724e-02, 8.522e-03, -1.649e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8520321B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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

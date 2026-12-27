"""US10185128B2/embodiment-10: miniature camera lens, 5 elements, 1.69 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.69 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.986, 0.426, (1.544, 55.9)),  # 1
    (-2.955, -0.036, None),
    (INF, 0.086, None),  # 3: stop
    (1.701, 0.22, (1.64, 23.3)),
    (1.284, 0.14, None),  # 5
    (2.7, 0.22, (1.64, 23.3)),
    (1.413, 0.055, None),
    (8.61, 0.665, (1.544, 55.9)),
    (-0.416, 0.05, None),
    (1.385, 0.222, (1.544, 55.9)),  # 10
    (0.348, 0.39, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.239, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.1685, -4.0852e-02, -4.9555e-01, 1.5281e+00, -3.45e+00, -8.0041e+00, 7.6949e-01),
    2: (12.919, -8.1076e-01, 3.799e+00, -2.0649e+01, 4.2573e+01, -1.4866e+01, 1.2164e+01),
    4: (-16.063, -9.4632e-01, 2.8212e-01, -2.6343e+00, -3.1236e+01, 3.2184e+01, -3.6777e+01),
    5: (-7.5198, -4.963e-01, -2.7259e+00, 1.0865e+01, -3.4113e+01, 1.7883e+01, -9.3253e+00),
    6: (0.0, -1.0047e+00, 2.9896e-01, 1.3807e+00, 1.6193e+01, -5.1062e+01, 0.0),
    7: (0.0, -7.3244e-01, 1.1922e+00, -2.6686e+00, 6.8624e+00, -7.662e+00, 0.0),
    8: (-39.045, 2.9795e-01, 8.098e-01, -3.7155e+00, 6.4838e+00, -3.9597e+00, -4.7878e-01),
    9: (-3.754, -6.77e-01, 1.3369e+00, -1.1972e+00, 4.3702e+00, -4.0503e+00, 0.0),
    10: (0.0, -1.0909e+00, 1.1736e+00, -5.6327e-01, -4.2485e-01, 6.2189e-01, -3.3483e-01),
    11: (-4.1571, -5.2035e-01, 6.3136e-01, -5.1004e-01, 1.7326e-01, 1.2064e-02, -2.3855e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185128B2/embodiment-10")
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

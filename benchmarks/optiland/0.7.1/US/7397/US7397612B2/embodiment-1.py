"""US7397612B2/embodiment-1: miniature camera lens, 3 elements, 2.32 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.32 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.35732, 2.566, (1.583, 30.2)),  # 1
    (0.63578, 0.504, None),
    (INF, 0.1, None),  # 3: stop
    (3.3306, 0.8, (1.543, 60.3)),
    (-0.79612, 0.07, None),  # 5
    (-0.94612, 0.509, (1.53, 55.8)),
    (-0.94544, 0.7, None),
    (INF, 0.3, (1.517, 64.1)),
    (INF, 0.5, None),
    (INF, 0.5, (1.497, 81.6)),  # 10
    (INF, 0.248, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.2116e-04, 1.78461e-03, -5.18023e-04, 7.4124e-05, 0.0, 0.0),
    2: (-0.907099, 4.96825e-01, 7.77828e-01, 1.24805e+00, 5.07108e+00, -2.03344e-06, 0.0),
    4: (0.0, -1.50601e-01, -4.05584e-02, -7.43785e-01, 1.14642e+00, 4.17264e-01, -1.76854e+00),
    5: (-0.508201, 1.98434e-02, 5.52466e-01, -1.35823e+00, 1.10492e+00, -1.00791e-02, 0.0),
    6: (0.0, 1.58606e-01, 5.63126e-01, -1.20772e-02, 1.51556e-01, 0.0, 0.0),
    7: (-1.12459, -1.90327e-02, 1.921e-02, 1.80596e-01, 5.8037e-02, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7397612B2/embodiment-1")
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

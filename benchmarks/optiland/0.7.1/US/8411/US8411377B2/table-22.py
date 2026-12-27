"""US8411377B2/table-22: miniature camera lens, 4 elements, 2.24 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.24 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.30836, 0.421, (1.534, 55.1)),  # 1
    (2.55616, 0.188, None),
    (INF, 0.177, None),  # 3: stop
    (-13.5038, 0.418, (1.534, 55.1)),
    (-1.67491, 0.2, None),  # 5
    (-0.84806, 0.512, (1.534, 55.1)),
    (-0.5142, 0.07, None),
    (-9.2702, 0.612, (1.614, 25.6)),
    (1.04944, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.51398, 3.78994e-01, -7.81723e-01, 4.65682e+00, -1.49151e+01, 2.43889e+01, -1.64213e+01),
    2: (20.2287, 1.37584e-02, -1.11765e-01, -7.19402e+00, 3.33881e+01, -6.10195e+01, -5.08232e+01),
    4: (-1.0, -5.55188e-01, 7.65457e-01, -1.16918e+01, 2.70203e+01, -4.46606e+00, -3.618e+02),
    5: (-0.027245, -5.08557e-01, -2.04956e-01, 1.68149e+00, 3.59369e-01, -1.49787e+01, 1.86104e+01),
    6: (-1.88476, -8.3283e-01, 3.97238e+00, -1.64256e+01, 5.25719e+01, -7.47312e+01, 3.80886e+01),
    7: (-2.87962, -9.34856e-01, 2.27414e+00, -4.18205e+00, 3.76182e+00, -1.00885e+00, 1.18842e+00),
    8: (-50.0, 8.08533e-02, -5.50046e-01, 2.52386e-01, -1.03876e-01, -2.54336e-02, 4.88813e-03),
    9: (-10.25, -1.17097e-01, 5.74866e-02, -7.65647e-02, 4.94615e-02, -1.54741e-02, 1.74973e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8411377B2/table-22")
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

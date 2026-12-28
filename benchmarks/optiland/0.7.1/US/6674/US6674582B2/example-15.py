"""US6674582B2/example-15: microscope zoom objective, 24 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, object distance, d15, d21, d26, d32
    1: (1.0, 157.0429, 0.11998, 14.4233, 0.30176, 27.13454),
    2: (1.0, 157.0429, 6.42908, 5.29924, 10.23431, 20.01694),
    3: (1.0, 157.0429, 22.58975, 0.29994, 0.29994, 18.79004),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (-0.3472, 5.7751e-05, 6.8382e-08, -7.4419e-11, 0.0),
}  # fmt: skip


def rows(d15, d21, d26, d32):
    """Radius, thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.848, 3.4742, 1.8061),
        (37.5379, 7.7321, 1.48749),  # 5
        (-68.7541, d32, None),
        (-14.7362, 2.0, 1.76182),
        (-10.0325, 1.555, 1.48749),
        (19.7504, 2.1785, None),
        (-15.6445, 1.16, 1.7495),  # 10
        (-18.4908, 1.734, 1.6516),
        (-14.341, d26, None),
        (19.4396, 3.554, 1.56907),
        (-41.5479, 0.1, None),
        (18.9264, 3.853, 1.497),  # 15
        (-23.2485, 1.662, 1.76182),
        (93.7329, d21, None),
        (73.7195, 2.616, 1.80518),
        (-11.0737, 1.0, 1.755),
        (37.0731, 1.0552, None),  # 20
        (-18.4364, 0.9, 1.741),
        (74.928, 1.123, 1.7847),
        (19.7607, d15, None),
        (17.613, 6.0, 1.43875),
        (-32.5105, 1.8, 1.834),  # 25
        (215.137, 0.12, None),
        (32.3425, 3.702, 1.43875),
        (-35.5168, 0.1, None),
        (14.7095, 5.133, 1.43875),
        (-120.262, 1.7, 1.79952),  # 30
        (21.0051, 2.902, 1.43875),
        (-873.3181, 0.08, None),
        (8.8997, 4.169, 1.56907),
        (21.7561, 0.12, None),
        (6.0829, 5.659, 1.58913),  # 35
        (-24.4918, 1.0, 1.8061),
        (5.2346, 0.8747, None),
        (INF, 0.17, 1.521),
        (INF, 0.00202, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance):
    lens = Optic("US6674582B2/example-15")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (epd, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd, distance)
    out[f"m_{position}"] = abs(value(lens.paraxial.magnification()))
print(json.dumps(out))

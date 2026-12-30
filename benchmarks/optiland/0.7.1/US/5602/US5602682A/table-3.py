"""Video camera lens with correcting plate, 9 elements, 6.27 mm, f/0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -1.094e-05, 1.2483e-07, -1.9506e-09, 9.7455e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (35.829, 1.49, 1.7725),  # 1
    (14.335, 4.91, None),
    (-112.034, 1.29, 1.51633),
    (21.403, 2.16, None),
    (155.159, 4.49, 1.84666),  # 5
    (-24.296, 0.1, None),
    (13.937, 3.74, 1.84666),
    (8.225, 7.09, None),
    (INF, 10.43, None),
    (-75.16, 6.36, 1.7725),  # 10
    (-18.342, 0.1, None),
    (52.875, 1.49, 1.84666),
    (12.314, 9.11, 1.7725),
    (-78.843, 0.1, None),
    (14.223, 6.36, 1.6691),  # 15
    (76.838, 1.8, None),
    (-500.0, 4.2, 1.49782),
    (500.0, 3.88, None),
    (INF, 0.8, 1.49782),
    (INF, 0.002416958, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5602682A/table-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["f_plate"] = focal_length(build(ROWS[16:18], first=17))
print(json.dumps(out))

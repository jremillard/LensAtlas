"""Wide-angle lens, 10 elements, 19.90392 mm, f/4.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (-1.0, -4.1789e-10, -4.0469e-13, 4.5702e-15, -7.4266e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (98.1428, 3.5002, 1.6935),  # 1
    (266.7137, 0.3009, None),
    (82.6252, 1.0, 1.651),
    (20.8409, 4.9601, None),
    (293.1384, 2.0056, 1.66672),  # 5
    (31.1213, 16.9947, None),
    (-242.3002, 2.0, 1.7495),
    (-38.6553, 19.4149, None),
    (INF, 4.2566, None),
    (148.8077, 2.9991, 1.744),  # 10
    (20.2679, 1.7977, None),
    (24.3637, 4.5157, 1.76182),
    (43.4439, 2.5559, None),
    (1817.937, 4.2645, 1.51633),
    (-28.0245, 21.1765, None),  # 15
    (-105.3265, 2.0252, 1.69895),
    (44.0869, 0.3433, None),
    (46.2314, 10.0009, 1.48749),
    (-26.3979, 1.9937, None),
    (63.9817, 4.2885, 1.51742),  # 20
    (-173.5883, 1.9994, None),
    (1605000.0, 0.0, 1001.0),
    (INF, 2.0, 1.694),
    (INF, 1.5, None),
    (INF, 18.5, 1.51633),  # 25
    (INF, 1.0, None),
    (INF, 50.5, 1.6968),
    (INF, 1.4994, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5923479A/example-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["fg1"] = focal_length(build(ROWS[0:8], first=1))
out["fg2"] = focal_length(build(ROWS[9:28], first=10))
print(json.dumps(out))

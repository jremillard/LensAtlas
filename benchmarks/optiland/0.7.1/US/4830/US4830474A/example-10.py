"""Camera lens, 6 elements, 36.77 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    8: (0.0, -0.001172, -1.403e-05, 6.496e-07, 5.932e-10, -4.268e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.35, 2.44, 1.7725),  # 1
    (76.74, 0.92, None),
    (-49.13, 1.29, 1.62004),
    (23.66, 1.74, None),
    (-75.67, 3.88, 1.7725),  # 5
    (-25.57, 1.77, None),
    (INF, 2.35, None),
    (20.03, 2.1, 1.834),
    (-109.99, 1.46, None),
    (-23.34, 1.41, 1.71736),  # 10
    (23.19, 1.66, None),
    (-24.39, 3.63, 1.6935),
    (-13.2, 27.8443, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4830474A/example-10")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_front"] = focal_length(build(ROWS[0:6], first=1))
print(json.dumps(out))

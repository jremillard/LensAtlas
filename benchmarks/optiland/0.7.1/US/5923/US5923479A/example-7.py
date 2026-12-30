"""Wide-angle lens, 8 elements, 17.9036 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.9  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-1.0, -2.3963e-10, 1.1382e-13, -6.2685e-17, 1.2423e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (96.3421, 10.0, 1.48749),  # 1
    (-6242.3757, 4.0, None),
    (66.8152, 4.0, 1.62041),
    (22.7627, 8.3857, None),
    (-2437.7114, 1.2, 1.62041),  # 5
    (26.0886, 31.012, None),
    (290.8099, 4.8634, 1.76182),
    (-71.7994, 18.0538, None),
    (INF, 2.0102, None),
    (31.9519, 1.8011, 1.72),  # 10
    (21.9036, 17.0037, None),
    (42.5728, 13.3054, 1.48749),
    (-45.4334, 1.001, None),
    (47.3546, 1.2, 1.76182),
    (26.4927, 1.9232, None),  # 15
    (36.7707, 6.3849, 1.48749),
    (-61.1527, 1.5, None),
    (1699000.0, 0.0, 1001.0),
    (INF, 2.0, 1.694),
    (INF, 1.5015, None),  # 20
    (INF, 10.0, 1.51633),
    (INF, 1.0, None),
    (INF, 50.0, 1.58267),
    (INF, 1.5167, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5923479A/example-7")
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
out["fg2"] = focal_length(build(ROWS[9:24], first=10))
print(json.dumps(out))

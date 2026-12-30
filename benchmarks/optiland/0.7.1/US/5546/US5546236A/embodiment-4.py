"""Camera lens, 5 elements, 28 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.1021, -2.2172e-05, -1.608e-07, -1.9674e-10),
    4: (0.0813, -2.4969e-05, -9.3991e-07, 1.0642e-07),
    10: (0.1596, -6.3132e-05, -1.2393e-06, 6.2992e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.369, 5.0, 1.79952),  # 1
    (43.194, 1.6, None),
    (590.244, 1.0, 1.76182),
    (8.47, 1.1, None),
    (18.4, 3.5, 1.883),  # 5
    (-19.719, 1.0, 1.53172),
    (39.685, 1.0, None),
    (INF, 1.0, None),
    (-20.311, 1.6, 1.51633),
    (-10.26, 18.832962, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5546236A/embodiment-4")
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

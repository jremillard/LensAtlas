"""Wide-angle lens, 6 elements, f = 1, f/2, half field 31 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-2.5783681, -6.038269e-05, -3.509827e-09, -1.522329e-11, -7.904167e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.2799, 0.0975, 1.7725),  # 1
    (0.723, 0.55441, None),
    (1.1692, 0.29379, 1.83481),
    (-2.3587, 0.13928, None),
    (INF, 0.41785, None),  # 5
    (-0.6203, 0.08357, 1.84666),
    (3.0773, 0.02152, None),
    (38.5701, 0.25215, 1.7725),
    (-0.9432, 0.02786, None),
    (-7.5568, 0.25186, 1.72916),  # 10
    (-1.1852, 0.15757, None),
    (1.6338, 0.26926, 1.49018),
    (INF, 0.1, None),
    (INF, 0.41785, 1.51633),
    (INF, 0.54632, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6353509B1/embodiment-1")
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

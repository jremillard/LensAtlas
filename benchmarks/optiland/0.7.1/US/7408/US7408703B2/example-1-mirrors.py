"""All-round camera, ring picture over two mirrors. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.577, 2.8e-05, 0.0, 0.0, 0.0),
    2: (-0.478, -3e-06, 0.0, 0.0, 0.0),
    9: (-0.814, -0.001304, -0.003388, 0.0004371, -7.611e-05),
    10: (7.287, -0.01214, 0.0006983, -0.0002812, 1.681e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.687, -3.68, "mirror"),  # 1
    (24.582, 3.68, "mirror"),
    (INF, 0.15, None),
    (-1.292, 1.1, 1.84666),
    (1.867, 1.69, 1.72916),  # 5
    (-3.223, 0.11, None),
    (5.759, 1.62, 1.72916),
    (-6.777, 0.11, None),
    (3.97, 1.62, 1.52404),
    (-11.959, 0.37, None),  # 10
    (INF, 2.0, 1.5168),
    (INF, 1.0336, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7408703B2/example-1-mirrors")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
out["f12"] = abs(focal_length(build(ROWS[0:2], first=1)))
print(json.dumps(out))

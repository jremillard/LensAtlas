"""Wide-angle lens, 5 elements, 0.95 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.048  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.974281, -0.041192, 0.005065, -0.0002),
    4: (-0.770286, -0.216903, -0.015592, -0.016246),
    5: (0.90886, -0.019677, -0.005351, -0.001061),
    6: (5.364467, 0.125059, -0.164217, 0.240824),
    10: (-0.841657, 0.019348, -0.012266, -0.00025),
    11: (-0.055434, 0.163871, -0.062138, 0.006209),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.52, 1.0, 1.835),  # 1
    (3.581, 1.78, None),
    (3.242, 0.85, 1.5327),
    (0.65, 0.82, None),
    (2.291, 1.61, 1.584),  # 5
    (4.625, 0.1, None),
    (INF, 0.05, None),
    (3.981, 1.18, 1.497),
    (-1.422, 1.1, None),
    (3.159, 1.52, 1.5327),  # 10
    (-4.561, 0.775, None),
    (INF, 0.4, 1.5163),
    (INF, 0.1, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8830298B2/table-1")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

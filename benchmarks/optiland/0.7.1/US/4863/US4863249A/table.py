"""Mirror and lens system that images a line of laser diodes, 0.5x, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.71  # no value depends on it
DISTANCE = 28.52  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.59e-05, -4.506e-08, -1.171e-10, -1.282e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-57.049, -28.52, "mirror"),  # 1
    (INF, -0.15, 1.516617),
    (INF, -23.5, None),
    (-25.3, -3.5, 1.484686),
    (-69.283, -18.25, None),  # 5
    (-41.867, -3.0, 1.557486),
    (27.1888, -0.1, None),
    (-8.7852, -10.0, 1.557486),
    (-10.669, -0.72, None),
    (INF, -3.2, 1.613741),  # 10
    (INF, 0.274, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4863249A/table")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
out["na"] = None  # this program cannot calculate it
print(json.dumps(out))

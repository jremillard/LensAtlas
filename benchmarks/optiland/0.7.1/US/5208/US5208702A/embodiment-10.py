"""Endoscope objective, 5 elements, 1 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A4, A6, A8
    11: (0.0, -0.17489, 0.024533, 0.014619, -0.0058959),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2669, 1.883),  # 1
    (0.818, 0.7056, None),
    (5.2806, 0.8024, 1.883),
    (-1.6378, 0.0528, None),
    (INF, 0.2372, 1.52287),  # 5
    (INF, 0.0178, None),
    (INF, 0.6524, 1.52),
    (INF, 0.5484, None),
    (9.775, 0.8685, 1.6968),
    (-1.3219, 0.2076, 1.84666),  # 10
    (-19.8012, 0.6378, None),
    (3.0054, 0.4864, 1.72916),
    (INF, 0.8897, 1.54814),
    (INF, 0.2372, 1.52287),
    (INF, -0.09998198, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5208702A/embodiment-10")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

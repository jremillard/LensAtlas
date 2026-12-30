"""Camera lens, 7 elements, 2.488 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.004176196, 0.0002551296, 0.0),
    14: (0.0, 0.0005408879, -0.0001377101, 4.3509e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (48.51387, 0.75, 1.805189),  # 1
    (2.913425, 2.542139, None),
    (-3.56499, 0.41003, 1.592824),
    (23.21659, 0.285732, None),
    (-106.072, 1.990305, 1.774002),  # 5
    (-5.01782, 0.08525, None),
    (3.699987, 1.709776, 1.910826),
    (7.249787, 1.680685, None),
    (INF, 0.067821, None),
    (3.705912, 1.293843, 1.592824),  # 10
    (-1.97141, 0.447431, 1.846666),
    (9.032643, 1.062894, None),
    (4.139499, 1.770446, 1.608858),
    (-9.27378, 0.5, None),
    (INF, 0.5, 1.516797),  # 15
    (INF, 0.724835, None),
    (INF, 0.4, 1.5168),
    (INF, 0.4, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11181725B1/lens-table-8")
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

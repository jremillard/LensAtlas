"""Camera lens with Fresnel face, 3.68 mm, f/2.8, example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, -0.002661284, 0.001640092),
    3: (-4.783934, 0.04119274, -0.004120893),
    4: (-4.783934, 0.04119274, -0.004120893),
    5: (-2.625853, -0.01153677, 0.00125931),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.054, None),  # 1
    (3.906, 2.853, 1.62),
    (1.966, 0.02, 1.492),
    (1.966, 1.625, 1.543),
    (-2.242, 1.0, None),  # 5
    (INF, 1.0, 1.517),
    (INF, 0.4842008, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6717747B2/example-4")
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

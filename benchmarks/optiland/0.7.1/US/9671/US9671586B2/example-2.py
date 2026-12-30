"""Camera lens, 7 elements, 1 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.483092

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.3144, 0.0491075, 0.000493583, 1.1287),
    11: (-2.1035, 0.0872058, 0.393067, 0.822753),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.92781, 0.03505, 1.5891),  # 1
    (0.51359, 0.55021, None),
    (0.89544, 0.21469, 1.816),
    (-1.10698, 0.05915, 1.5814),
    (3.28604, 0.16649, None),  # 5
    (INF, 0.30689, None),
    (-0.5813, 0.05039, 1.8052),
    (6.6419, 0.14459, 1.816),
    (-0.85816, 0.00438, None),
    (-4.65103, 0.09639, 1.7725),  # 10
    (-1.11529, 0.43967, None),
    (3.50511, 0.08763, 1.755),
    (-68.4765, 0.67088, None),
    (INF, 0.06966, 1.5168),
    (INF, 0.04381, None),  # 15
    (INF, 0.03067, 1.5168),
    (INF, 0.03067, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9671586B2/example-2")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=32.97)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""Wide-angle lens, 6 elements, 5.335 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 3.33437

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.5057, -0.0056702, 0.0003103, -1.0347e-05, 1.5386e-07),
    2: (-2.7781, 0.0026087, -0.00016268, 2.1555e-05, -7.3796e-07),
    6: (0.0, -9.8803e-05, -3.2297e-06, 1.9857e-07, -8.7236e-09),
    7: (0.0, 0.00026671, -6.0984e-06, 4.9488e-07, -1.3612e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.78, 1.0, 1.8411),  # 1
    (2.943, 2.333, None),
    (-21.774, 4.93, 1.8081),
    (-11.651, 0.608, None),
    (INF, 2.848, None),  # 5
    (22.292, 3.16, 1.592),
    (-7.88, 0.15, None),
    (33.098, 3.25, 1.603),
    (-8.0, 0.7, 1.7618),
    (26.023, 0.15, None),  # 10
    (19.336, 2.65, 1.618),
    (-26.047, 1.0, None),
    (INF, 0.9, 1.5163),
    (INF, 6.321, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11703666B2/embodiment-2")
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
lens = build(ROWS, angle=59.07)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

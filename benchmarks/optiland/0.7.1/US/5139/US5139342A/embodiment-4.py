"""Camera lens, 4 elements, 50 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 25.0

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 8.4878e-07, -1.0329e-08),
    3: (0.0, 1.3647e-05, -1.565e-09),
    7: (0.0, 6.8176e-06, 2.8081e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (29.1884, 7.0, 1.883),  # 1
    (-47.1833, 2.0, 1.5927),
    (22.1715, 4.0, None),
    (INF, 3.0, None),
    (-24.2856, 4.0, 1.5927),  # 5
    (20.2644, 17.2218, 1.7865),
    (-32.7475, 37.117436, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5139342A/embodiment-4")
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
lens = build(ROWS, angle=23.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

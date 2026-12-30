"""Phone camera lens with four elements, 1.86 mm F/2.4, primary imager. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 2
EPD = 0.77006
DISTANCE = 500.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.0, -0.2991295, -0.42082126, -3.6053673, 0.0, 0.0, 0.0),
    4: (-1.0, -0.41392061, 0.2210383, -0.95601401, 0.0, 0.0, 0.0),
    5: (-1.0, 0.66300841, 0.80122276, -0.22383053, 0.0, 0.0, 0.0),
    6: (-1.0, 0.27749396, -0.14332913, 0.6634148, 0.0, 0.0, 0.0),
    7: (-1.0, 0.36093422, -1.9277157, 2.8468809, -2.4050601, 0.60484699, 0.0),
    8: (-1.0, 0.054752217, -0.72010582, 0.85243312, -0.54478282, 0.15635114, 0.0),
    9: (-1.0, -1.1857992, 1.0065905, -0.70869252, 0.38778321, -0.10586822, 0.0084956013),
    10: (-1.0, -0.79559643, 0.55726202, -0.25233833, 0.058308261, -0.0058827675, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (INF, 0.015, None),
    (1.78771851, 0.7, 1.547239),
    (-0.798945469, 0.2193477, None),
    (-0.456155684, 0.379, 1.644357),  # 5
    (-1.062717371, 0.06708561, None),
    (2.212648926, 0.353, 1.644357),
    (1.662528854, 0.06708557, None),
    (0.717204676, 0.436, 1.537302),
    (0.842116368, 0.2082446, None),  # 10
    (INF, 0.3, 1.518723),
    (INF, 0.15, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9405096B2/primary-imager")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
lens = build(ROWS, angle=40.05)
out["ih"] = chief_ray_height(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))

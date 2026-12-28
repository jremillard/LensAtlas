"""US11460676B2/example-1: wide-angle lens, 8 elements, 1.107 mm, f/4.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 18.0
STOP = 10
EPD = 1.107 / 4.19
HALF_FIELD = 79.6

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (INF, 0.4, (1.88815, 40.76)),  # 1
    (1.6173, 0.6234, None),
    (INF, 0.3, (1.523, 65.12)),
    (INF, 0.2296, None),
    (-3.8077, 0.32, (1.88815, 40.76)),  # 5
    (1.6097, 0.871, (1.85504, 23.78)),
    (-8.9002, 0.3459, None),
    (1.6874, 0.5682, (1.48915, 70.23)),
    (2.0105, 1.81407, None),
    (INF, 0.03, None),  # 10: stop
    (3.551, 0.45, (1.68084, 54.89)),
    (-1.3567, 0.3, (1.82017, 46.62)),
    (-12.9458, 1.2362, None),
    (92.317, 0.9, (1.68084, 54.89)),
    (-1.4523, 0.35, (1.85504, 23.78)),  # 15
    (-2.3536, 0.2964, None),
    (INF, 0.2, (1.54617, 69.87)),
    (INF, 0.16, (1.3786, 106.18)),
    (INF, 0.22, None),
    (INF, 5.541, (1.64129, 55.38)),  # 20
    (INF, 0.3199, (1.507, 63.26)),
    (INF, -0.000192, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-34.9348, -1.6411e-02, 1.8958e-03, -5.5499e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11460676B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
            material=AbbeMaterialE(*glass) if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))

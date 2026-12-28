"""US11460676B2/example-6: wide-angle lens, 7 elements, 1.105 mm, f/4. Optiland 0.7.1.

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
EPD = 1.105 / 4
HALF_FIELD = 79.9

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (INF, 0.4, (1.88815, 40.76)),  # 1
    (1.5105, 0.53, None),
    (INF, 0.3, (1.523, 65.12)),
    (INF, 0.1992, None),
    (-3.7804, 0.32, (1.88815, 40.76)),  # 5
    (1.5243, 0.7221, (1.85504, 23.78)),
    (-8.7864, 0.24059, None),
    (1.666, 0.5194, (1.48915, 70.23)),
    (1.9734, 1.67063, None),
    (INF, 0.0283, None),  # 10: stop
    (3.8348, 0.6882, (1.59732, 67.74)),
    (-52.3813, 1.3034, None),
    (47.4038, 0.9, (1.68084, 54.89)),
    (-1.3706, 0.35, (1.86784, 22.73)),
    (-2.2661, 0.2402, None),  # 15
    (INF, 0.2, (1.54617, 69.87)),
    (INF, 0.16, (1.3786, 106.18)),
    (INF, 0.22, None),
    (INF, 5.541, (1.64129, 55.38)),
    (INF, 0.3171, (1.507, 63.26)),  # 20
    (INF, 0.000088, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-5.9414, 0.0, 0.0, 0.0),
    13: (341.6896, -1.4297e-02, 7.303e-04, 7.3026e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11460676B2/example-6")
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

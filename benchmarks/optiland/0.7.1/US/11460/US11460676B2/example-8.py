"""US11460676B2/example-8: wide-angle lens, 7 elements, 1.101 mm, f/3.97. Optiland 0.7.1.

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
EPD = 1.101 / 3.97
HALF_FIELD = 80.7

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (INF, 0.4, (1.88815, 40.76)),  # 1
    (1.5115, 0.53, None),
    (INF, 0.3, (1.523, 65.12)),
    (INF, 0.1992, None),
    (-3.7868, 0.32, (1.88815, 40.76)),  # 5
    (1.5255, 0.7215, (1.85504, 23.78)),
    (-8.7499, 0.24009, None),
    (1.6645, 0.5189, (1.48915, 70.23)),
    (1.9756, 1.66916, None),
    (INF, 0.0278, None),  # 10: stop
    (3.8113, 1.6993, (1.59732, 67.74)),
    (-54.3575, 0.7091, None),
    (48.7589, 0.9, (1.68084, 54.89)),
    (-1.3696, 0.35, (1.86784, 22.73)),
    (-2.2689, 0.2402, None),  # 15
    (INF, 0.2, (1.54617, 69.87)),
    (INF, 0.16, (1.3786, 106.18)),
    (INF, 0.22, None),
    (INF, 5.541, (1.64129, 55.38)),
    (INF, 0.3099, (1.507, 63.26)),  # 20
    (INF, -0.00013, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-5.8413, 0.0, 0.0, 0.0),
    13: (341.6894, -1.4541e-02, 8.1408e-04, 9.062e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11460676B2/example-8")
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

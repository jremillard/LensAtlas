"""US11460676B2/example-4: wide-angle lens, 8 elements, 1.173 mm, f/4.37. Optiland 0.7.1.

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
EPD = 1.173 / 4.37
HALF_FIELD = 69.6

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (INF, 0.4, (1.88815, 40.76)),  # 1
    (1.767, 0.6201, None),
    (INF, 0.3, (1.523, 65.12)),
    (INF, 0.2296, None),
    (-3.8611, 0.32, (1.88815, 40.76)),  # 5
    (1.5941, 0.871, (1.85504, 23.78)),
    (-9.6188, 0.43375, None),
    (2.0496, 1.0018, (1.48915, 70.23)),
    (2.6514, 1.80847, None),
    (INF, 0.03, None),  # 10: stop
    (4.5635, 0.52, (1.68084, 54.89)),
    (-1.2808, 0.3, (1.79196, 47.37)),
    (-11.8873, 1.2686, None),
    (-69.4642, 0.9, (1.68084, 54.89)),
    (-1.4727, 0.35, (1.85504, 23.78)),  # 15
    (-2.3227, 0.11, None),
    (INF, 0.2, (1.54617, 69.87)),
    (INF, 0.16, (1.3786, 106.18)),
    (INF, 0.22, None),
    (INF, 6.541, (1.64129, 55.38)),  # 20
    (INF, 0.3198, (1.507, 63.26)),
    (INF, 0.000359, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    14: (303.7869, -1.3218e-02, 2.5417e-05, 2.5201e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11460676B2/example-4")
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

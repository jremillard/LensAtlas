"""US11460676B2/example-5: wide-angle lens, 8 elements, 1.182 mm, f/4.38. Optiland 0.7.1.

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
EPD = 1.182 / 4.38
HALF_FIELD = 69.5

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (INF, 0.4, (1.88815, 40.76)),  # 1
    (1.8017, 0.7306, None),
    (INF, 0.3, (1.523, 65.12)),
    (INF, 0.2296, None),
    (-4.0155, 0.32, (1.88815, 40.76)),  # 5
    (1.4687, 0.871, (1.85504, 23.78)),
    (-10.0338, 0.4091, None),
    (2.0337, 0.978, (1.48915, 70.23)),
    (2.6032, 1.77117, None),
    (INF, 0.03, None),  # 10: stop
    (5.7412, 0.52, (1.68084, 54.89)),
    (-1.1934, 0.3, (1.79196, 47.37)),
    (-11.9828, 0.9523, None),
    (-61.419, 0.9, (1.68084, 54.89)),
    (-1.4242, 0.35, (1.85504, 23.78)),  # 15
    (-2.1999, 0.11, None),
    (INF, 0.2, (1.54617, 69.87)),
    (INF, 0.16, (1.3786, 106.18)),
    (INF, 0.22, None),
    (INF, 7.041, (1.64129, 55.38)),  # 20
    (INF, 0.3199, (1.507, 63.26)),
    (INF, 0.000054, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    14: (237.0071, -1.5143e-02, 1.2981e-03, -3.8382e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11460676B2/example-5")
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

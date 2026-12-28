"""US11460676B2/example-2: wide-angle lens, 8 elements, 1.101 mm, f/4.25. Optiland 0.7.1.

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
EPD = 1.101 / 4.25
HALF_FIELD = 80.5

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (INF, 0.4, (1.88815, 40.76)),  # 1
    (1.4893, 0.53, None),
    (INF, 0.3, (1.523, 65.12)),
    (INF, 0.1992, None),
    (-3.375, 0.32, (1.88815, 40.76)),  # 5
    (1.4969, 0.8016, (1.85504, 23.78)),
    (-9.6452, 0.27139, None),
    (1.6129, 0.5058, (1.48915, 70.23)),
    (1.8991, 1.68431, None),
    (INF, 0.0192, None),  # 10: stop
    (2.8602, 0.45, (1.65141, 53.02)),
    (-1.455, 0.3, (1.82017, 46.62)),
    (-9.634, 1.1665, None),
    (686.1721, 0.9, (1.68084, 54.89)),
    (-1.3926, 0.35, (1.85504, 23.78)),  # 15
    (-2.3789, 0.2646, None),
    (INF, 0.2, (1.54617, 69.87)),
    (INF, 0.16, (1.3786, 106.18)),
    (INF, 0.22, None),
    (INF, 5.541, (1.64129, 55.38)),  # 20
    (INF, 0.3179, (1.507, 63.26)),
    (INF, 0.000147, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    14: (363.9601, -1.7143e-02, -2.7983e-04, 6.2807e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11460676B2/example-2")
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

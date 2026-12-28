"""US11460676B2/example-7: eight-element endoscope wide-angle lens, object at 18 mm. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
E = 0.546074
HALF_FIELD = 70.5
EPD = 1.174 / 4.32
OBJECT = 18.0

ROWS = [  # radius, thickness, (ne, Ve)
    (INF, 0.4, (1.88815, 40.76)),
    (1.8159, 0.7286, None),
    (INF, 0.3, (1.523, 65.12)),
    (INF, 0.2296, None),
    (-4.0271, 0.32, (1.88815, 40.76)),
    (1.465, 0.871, (1.85504, 23.78)),
    (-10.1555, 0.40945, None),
    (2.0287, 0.9794, (1.48915, 70.23)),
    (2.6203, 1.76814, None),
    (INF, 0.03, None),
    (5.4027, 0.52, (1.68084, 54.89)),
    (-1.1831, 1, (1.79196, 47.37)),
    (-13.0433, 0.5564, None),
    (-43.7129, 0.9, (1.68084, 54.89)),
    (-1.4349, 0.35, (1.85504, 23.78)),
    (-2.2096, 0.11, None),
    (INF, 0.2, (1.54617, 69.87)),
    (INF, 0.16, (1.3786, 106.18)),
    (INF, 0.22, None),
    (INF, 7.041, (1.64129, 55.38)),
    (INF, 0.3194, (1.507, 63.26)),
    (INF, 0.000173, None),
]
ASPHERE_14 = (237.0218, -1.49e-02, 1.4311e-03, -6.0966e-04)  # K, A4 to A8


def value(x):
    return float(np.ravel(x)[0])


def build(distance):
    lens = Optic("US11460676B2/example-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        extra = {}
        if i == 14:
            conic, *terms = ASPHERE_14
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
            is_stop=i == 10,
            **extra,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=HALF_FIELD)
    lens.wavelengths.add(E, is_primary=True)
    return lens


out = {"f": value(build(OBJECT).paraxial.f2())}

# The chief ray leaves the object at the half field angle. Optiland places the point of a near object
# with the paraxial entrance pupil, and the real chief ray from there has another angle. So the ray
# is traced with the object at infinity: at this angle only one ray meets the center of the stop.
lens = build(INF)
lens.ray_tracer.set_aiming("robust")
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, E).y))
print(json.dumps(out))

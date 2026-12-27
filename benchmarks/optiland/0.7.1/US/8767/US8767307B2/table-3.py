"""US8767307B2/table-3: five-element endoscope wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
E = 0.546074
HALF_FIELD = 66.5
EPD = 1 / 7.1
OBJECT_DISTANCE = 10.506

ROWS = [  # radius, thickness, (ne, Ve)
    (INF, 0.0588, None),
    (-0.8303, 0.4203, (1.73234, 54.68)),
    (-0.3175, 0.1051, (1.93429, 18.9)),
    (-0.5661, 0.021, None),
    (-2.9598, 0.5293, (1.53336, 56)),
    (-1.492, 0.021, None),
    (-11.9054, 0.4069, (1.73234, 54.68)),
    (-2.0416, 0.021, None),
    (1.6084, 0.3502, (1.53336, 56)),
    (1.146, 0.4678, None),
    (INF, 0.4202, (1.51825, 64.14)),
    (INF, 0.07, None),
    (INF, 0.0, None),
]

ASPHERES = {  # K, A4, A6, A8
    4: (-0.503, 7.1355e-01, -9.1217e-01, 0.0),
    6: (0.2997, -7.2345e-01, 6.7007e-01, -7.3451e-01),
    9: (0.2571, 4.72e-03, 2.5175e-03, -3.3216e-03),
}


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8767307B2/table-3")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {"surface_type": "even_asphere", "conic": conic}
        extra["coefficients"] = [0.0, *terms]  # starts with r^2
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 1,
        material=AbbeMaterialE(*glass) if glass else "air", **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(E, is_primary=True)
lens.ray_tracer.set_aiming("robust")

out = {"f": value(lens.paraxial.f2()), "ih": abs(value(lens.trace_generic(0, 1, 0, 0, E).y))}
print(json.dumps(out))

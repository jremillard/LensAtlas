"""US12326610B2/example-5: camera lens, 12 elements, 48.251 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 48.251 / 1.86
HALF_FIELD = 24.1389

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.6669, 5.9145, (1.87383, 28.2)),  # 1
    (89.3248, 0.01, (1.56732, 42.8)),
    (89.3248, 1.2, (1.56476, 44.3)),
    (18.2021, 12.1199, None),
    (-24.3525, 1.2, (1.6355, 33)),  # 5
    (26.7755, 0.01, (1.56732, 42.8)),
    (26.7755, 7.53, (1.61871, 62.6)),
    (-48.9358, 0.738, None),
    (INF, 2.87, None),  # 9: stop
    (44.1339, 7.8527, (1.59282, 68.6)),  # 10
    (-49.0589, 0.3, None),
    (125.878, 4.6108, (1.5157, 55.8)),
    (-52.7944, 1.8, None),
    (-158.7794, 4.0226, (1.51607, 56.3)),
    (53.8092, 15.2361, None),  # 15
    (-66.8638, 5.0, (1.5157, 55.8)),
    (-32.4883, 3.4679, None),
    (-74.0713, 3.6069, (1.79788, 47)),
    (-38.6479, 6.3104, None),
    (-24.659, 1.2, (1.61615, 34.6)),  # 20
    (-86.8721, 12.9, None),
    (INF, 2.1, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -6.37727e-06, -1.76312e-09, 3.35755e-11, -5.80543e-14),
    13: (0.0, 1e-05, 3.57664e-09, 0.0, 0.0),
    14: (0.0, 4.63373e-05, -1.36197e-07, 2.81755e-10, -2.83756e-13),
    15: (-1.42129, 5.75463e-05, -1.26605e-07, 2.08207e-10, 0.0),
    16: (0.0, 4.02715e-05, -1.74585e-08, -6.66628e-11, 0.0),
    17: (0.0, 2.94254e-05, -8.09409e-09, -2.80268e-11, -1.55405e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12326610B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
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
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

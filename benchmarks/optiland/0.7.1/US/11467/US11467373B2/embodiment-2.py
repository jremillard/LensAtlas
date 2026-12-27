"""US11467373B2/embodiment-2: wide-angle lens, 4 elements, 1.217 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.217 / 2.05
HALF_FIELD = 52.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.679, None),  # 1: stop
    (1.816, 0.368, (1.6153, 25.94)),
    (0.558, 0.309, None),
    (5.493, 0.485, (1.5346, 55.69)),
    (82.84, 0.056, None),  # 5
    (0.601, 0.739, (1.5346, 55.69)),
    (-0.62, 0.037, None),
    (3.378, 0.231, (1.67, 19.39)),
    (0.564, 0.33, None),
    (INF, 0.61, (1.5168, 64.17)),  # 10
    (INF, 0.19, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-33.638, 1.2039e+00, -6.5444e+00, 6.0213e+01, -5.1269e+02, 3.288e+03, -1.403e+04, 3.6601e+04, -5.2397e+04, 3.143e+04),
    3: (-9.5611, 6.9613e+00, -4.0468e+01, 1.1726e+03, -2.9757e+04, 4.6063e+05, -4.1769e+06, 2.293e+07, -7.3203e+07, 1.0916e+08),
    4: (-943.34, 3.8571e-01, 3.0435e+00, -2.8862e+02, 7.485e+03, -1.012e+05, 8.1043e+05, -4.0924e+06, 1.2853e+07, -1.9479e+07),
    5: (638.25, -5.0576e+00, 3.2222e+01, -2.2791e+02, 1.2449e+03, -4.7393e+03, 1.2024e+04, -1.9961e+04, 1.8672e+04, -3.9747e+03),
    6: (-9.583, 1.5268e-01, -1.6595e+00, 1.4149e+01, -6.5597e+01, 2.1629e+02, -4.9357e+02, 6.6666e+02, -4.5069e+02, 1.0749e+02),
    7: (-1.3905, 2.6447e+00, -2.0448e+01, 1.1331e+02, -4.2618e+02, 1.1654e+03, -2.2728e+03, 2.887e+03, -2.1037e+03, 6.7645e+02),
    8: (-326.72, 3.5218e-01, -2.6369e+01, 2.1418e+02, -9.892e+02, 2.9952e+03, -6.0644e+03, 7.8529e+03, -5.8058e+03, 1.8468e+03),
    9: (-0.85224, -4.0071e+00, 1.5617e+01, -4.8404e+01, 1.1354e+02, -1.982e+02, 2.4558e+02, -2.0006e+02, 9.4973e+01, -1.9712e+01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11467373B2/embodiment-2")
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

"""US9405108B2/example-3: camera lens, 15 elements, 10 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 10 / 2.5
HALF_FIELD = 31.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (44.4548, 5.139, (1.62299, 58.16)),  # 1
    (449.9823, 0.053, None),
    (33.6464, 1.073, (1.618, 63.33)),
    (16.942, 6.722, None),
    (-96.1192, 0.858, (1.8, 29.84)),  # 5
    (28.6256, 21.069, None),
    (-61.4227, 2.148, (1.618, 63.33)),
    (40.3354, 8.47, None),
    (-90.4267, 2.148, (1.6134, 44.27)),
    (-26.191, 16.083, None),  # 10
    (23.6952, 2.49, (1.62004, 36.26)),
    (145.1646, 0.0, None),
    (22.5174, 0.805, (1.497, 81.54)),
    (16.1394, 24.258, None),
    (INF, 7.381, None),  # 15: stop
    (115.8703, 3.752, (1.497, 81.54)),
    (-14.833, 0.054, None),
    (-14.8044, 1.611, (1.84501, 43.5)),
    (-20.776, 0.268, None),
    (24.8007, 0.268, (1.52771, 41.85)),  # 20
    (35.174, 0.536, (1.84499, 39.4)),
    (18.1974, 2.746, None),
    (-11.8592, 1.617, (1.82521, 45.48)),
    (40.1636, 3.549, (1.497, 81.54)),
    (-18.0499, 0.591, None),  # 25
    (131.9405, 4.852, (1.497, 81.54)),
    (-16.1881, 0.269, None),
    (35.7619, 2.975, (1.497, 81.54)),
    (-97.0667, 9.663, None),
    (INF, 37.576, (1.51633, 64.14)),  # 30
    (INF, 1.61, (1.50847, 61.19)),
    (INF, 0.004451, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-4.0102846, 2.4570443e-05, -1.406127e-07, 1.1295324e-09, -2.1103229e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405108B2/example-3")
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

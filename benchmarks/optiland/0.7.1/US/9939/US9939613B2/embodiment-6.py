"""US9939613B2/embodiment-6: wide-angle lens, 5 elements, 1.042 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.042 / 2.07
HALF_FIELD = 53.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.0062, 0.6, (1.83481, 42.7)),  # 1
    (3.007, 2.4028, None),
    (-27.0692, 0.7376, (1.7725, 49.6)),
    (1.8906, 0.7743, None),
    (141.8281, 2.8205, (1.90366, 31.3)),  # 5
    (-4.1616, 0.2077, None),
    (INF, 0.7863, None),  # 7: stop
    (2.7006, 3.0519, (1.72903, 54)),
    (-1.3696, 0.5, (2.1478, 17.3)),
    (-2.9999, 1.3678, None),  # 10
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.0959574, 3.40436e-03, 2.98797e-03, -6.90765e-04),
    9: (-1.00383, -2.77855e-02, 4.22185e-04, 6.41574e-03),
    10: (-11.4849, -2.72463e-02, 1.80108e-02, 1.82867e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9939613B2/embodiment-6")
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

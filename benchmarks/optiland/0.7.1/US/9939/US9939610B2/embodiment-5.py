"""US9939610B2/embodiment-5: wide-angle lens, 5 elements, 1.976 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.976 / 2.04
HALF_FIELD = 72.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.6, (1.5336, 56.2)),  # 1
    (3.0558, 0.83, None),
    (3.7993, 0.7, (1.5336, 56.2)),
    (1.3838, 1.3641, None),
    (12.8123, 1.9999, (1.92286, 20.9)),  # 5
    (-6.6751, 0.05, None),
    (INF, 0.1, None),  # 7: stop
    (3.1977, 0.7, (1.6345, 23.9)),
    (0.8338, 2.4356, (1.5336, 56.2)),
    (-2.5671, 3.1286, None),  # 10
    (INF, 0.3, (1.5168, 64.1)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-2.8734, -1.03518e-02, -9.45778e-07, 0.0, 0.0, 0.0),
    4: (-0.619061, -1.62111e-02, -1.68129e-03, 0.0, 0.0, 0.0),
    8: (-4.34843, -3.85851e-03, 9.10721e-03, -6.69302e-03, 1.93123e-03, 0.0),
    9: (-0.790837, -1.01176e-01, -3.87581e-02, 5.24043e-02, -2.98829e-02, 5.75267e-03),
    10: (-4.14903, -1.26985e-02, 2.39974e-03, 5.48453e-04, -3.7794e-05, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9939610B2/embodiment-5")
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

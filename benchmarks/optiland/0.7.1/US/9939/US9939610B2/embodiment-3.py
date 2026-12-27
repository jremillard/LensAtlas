"""US9939610B2/embodiment-3: wide-angle lens, 5 elements, 1.938 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.938 / 2.05
HALF_FIELD = 72.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 1.6, (1.5168, 64.2)),  # 1
    (6.3721, 0.59, None),
    (22.4715, 0.5, (1.5336, 56.2)),
    (1.3247, 1.21, None),
    (7.6728, 1.76, (1.84666, 23.8)),  # 5
    (-5.2725, 0.05, None),
    (INF, 0.1, None),  # 7: stop
    (3.0898, 0.7, (1.6345, 23.9)),
    (0.8206, 2.97, (1.5336, 56.2)),
    (-2.2899, 2.4153, None),  # 10
    (INF, 0.3, (1.5168, 64.1)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-304.111, -1.23183e-02, 2.215e-04, 8.33625e-05, 2.36602e-05, -3.4864e-06),
    4: (-0.60794, -1.63001e-02, -1.06779e-02, 3.45789e-04, 8.85768e-04, -1.87582e-04),
    8: (-4.12479, -2.72077e-03, 9.08087e-03, -7.6353e-03, 2.37777e-03, 2.94662e-04),
    9: (-0.82836, -1.05662e-01, 3.02353e-02, -3.19613e-02, 2.51526e-02, -7.3338e-03),
    10: (-3.64838, -1.19424e-02, 3.94125e-03, 7.29866e-04, -5.04016e-04, 7.41959e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9939610B2/embodiment-3")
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

"""US8704937B2/example-2: miniature camera lens, 4 elements, 2.536 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.536 / 2.8
HALF_FIELD = 44.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.074, None),  # 1: stop
    (3.243, 0.447, (1.5447, 56.15)),
    (-3.008, 0.349, None),
    (-8.166, 0.26, (1.63469, 23.87)),
    (2.164, 0.05, None),  # 5
    (11.341, 1.073, (1.5447, 56.15)),
    (-0.565, 0.059, None),
    (-500.0, 0.478, (1.5447, 56.15)),
    (0.616, 1.118, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-15.254, -1.166e-01, -2.3615e-02, -5.4882e-01, 4.8275e-02, 0.0, 0.0),
    3: (16.811, -1.8499e-01, 1.3835e-01, -3.5475e-01, 7.7187e-01, 0.0, 0.0),
    4: (39.892, -6.2126e-01, 3.7195e-01, -1.9689e-02, 2.9557e-01, -4.1585e-01, 0.0),
    5: (-33.683, -2.7001e-01, 1.961e-01, 3.5236e-02, -2.0855e-01, 1.0067e-01, 0.0),
    6: (90.0, -1.7605e-01, 3.2712e-01, -2.6924e-01, 1.6605e-01, -4.4667e-02, 0.0),
    7: (-3.1627, -3.1421e-01, 3.1128e-01, -2.4095e-01, 1.4896e-01, -4.7664e-03, 0.0),
    8: (-90.0, -1.0588e-01, -7.9917e-02, 1.2471e-01, -5.6236e-02, 5.375e-04, 2.442e-03),
    9: (-5.4049, -1.2955e-01, 6.0654e-02, -2.0328e-02, 4.2656e-03, -6.2034e-04, 4.1973e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8704937B2/example-2")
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

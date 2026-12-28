"""US8704937B2/example-8: miniature camera lens, 4 elements, 2.535 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.535 / 2.8
HALF_FIELD = 44.324

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.561, 0.421, (1.5447, 56.15)),  # 1
    (-4.752, -0.005, None),
    (INF, 0.507, None),  # 3: stop
    (-4.145, 0.27, (1.63469, 23.87)),
    (2.805, 0.05, None),  # 5
    (8.315, 1.082, (1.5447, 56.15)),
    (-0.851, 0.05, None),
    (1.04, 0.4, (1.5447, 56.15)),
    (0.549, 1.3571, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (18.171, -1.3883e-01, -2.0287e-01, 1.1037e-01, -4.6731e-01, 0.0, 0.0),
    2: (-38.314, -1.839e-01, -2.5883e-01, 6.3256e-01, -9.4019e-01, 0.0, 0.0),
    4: (21.624, -6.0941e-01, 7.1699e-01, -6.2853e-01, -9.2867e-01, 1.2861e+00, 0.0),
    5: (-90.0, -3.2546e-01, 3.5043e-01, -2.0668e-01, -1.6468e-01, 1.4187e-01, 0.0),
    6: (-36.879, -1.3624e-01, 3.2628e-01, -3.6534e-01, 2.2437e-01, -5.2067e-02, 0.0),
    7: (-3.2944, -2.419e-01, 2.5809e-01, -2.691e-01, 1.8941e-01, -3.9948e-02, 0.0),
    8: (-3.7483, -1.453e-01, -1.4589e-02, 4.6366e-02, -2.3103e-02, 5.1407e-03, -4.0592e-04),
    9: (-2.5349, -1.6754e-01, 8.5564e-02, -3.194e-02, 7.8447e-03, -1.1504e-03, 7.2555e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8704937B2/example-8")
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

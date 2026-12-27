"""US9939610B2/embodiment-1: wide-angle lens, 5 elements, 1.949 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.949 / 2.06
HALF_FIELD = 72.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (117.2702, 0.8, (1.5168, 64.2)),  # 1
    (8.122, 0.83, None),
    (204.6956, 0.7, (1.5336, 56.2)),
    (1.3171, 1.1919, None),
    (6.2727, 2.1389, (1.71736, 29.5)),  # 5
    (-4.7602, 0.05, None),
    (INF, 0.1, None),  # 7: stop
    (3.1683, 0.7964, (1.6345, 23.9)),
    (0.8416, 2.6267, (1.5336, 56.2)),
    (-2.499, 2.6415, None),  # 10
    (INF, 0.3, (1.5168, 64.1)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (1000.0, -8.26736e-03, 6.3036e-04, -2.0038e-05, 0.0, 0.0),
    4: (-0.602742, -1.11343e-02, -4.17757e-03, -4.28238e-04, 0.0, 0.0),
    8: (-4.50671, -4.38365e-03, 8.87783e-03, -6.35719e-03, 2.30638e-03, 0.0),
    9: (-0.795705, -1.17372e-01, -3.31253e-02, 6.06183e-02, -3.32809e-02, 6.06336e-03),
    10: (-4.02485, -9.61783e-03, 3.41167e-03, 3.86418e-04, -9.72353e-05, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9939610B2/embodiment-1")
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

"""US9494773B2/embodiment-6: miniature camera lens, 5 elements, 3.822 mm, f/2.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.822 / 2.53
HALF_FIELD = 35.71

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.145, None),  # 1: stop
    (1.533, 0.55, (1.5251, 56.27)),
    (-5.177, 0.025, None),
    (48.409, 0.3, (1.6142, 25.58)),
    (2.251, 0.484, None),  # 5
    (-10.434, 0.431, (1.5251, 56.27)),
    (-3.504, 0.12, None),
    (-1.397, 0.347, (1.5251, 56.27)),
    (-1.558, 0.227, None),
    (2.373, 0.871, (1.5251, 56.27)),  # 10
    (1.406, 0.3, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.652, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.684, 3.047e-02, 1.551e-02, -4.998e-02, -6.136e-02, -6.908e-02, 0.0, 0.0),
    3: (13.96, 8.522e-02, -2.567e-01, 2.217e-01, -1.726e-01, -5.786e-02, 0.0, 0.0),
    4: (0.0, 3.763e-02, -2.761e-02, -1.429e-01, 2.928e-01, -1.442e-01, 0.0, 0.0),
    5: (1.954, -5.319e-02, 2.112e-01, -3.525e-01, 3.538e-01, -9.963e-02, 0.0, 0.0),
    6: (36.31, -1.312e-01, -3.502e-02, 1.689e-01, -7.447e-02, -3.928e-02, 1.025e-02, 0.0),
    7: (0.0, -4.673e-02, -5.638e-02, 1.171e-01, -3.44e-02, 4.136e-04, 5.085e-04, 0.0),
    8: (-7.396, 8.896e-02, -2.485e-02, -7.404e-02, 7.842e-02, -2.094e-02, -1.782e-04, 0.0),
    9: (-8.09, -6.682e-02, 1.501e-01, -1.643e-01, 8.83e-02, -1.837e-02, 4.846e-04, 0.0),
    10: (0.0, -2.552e-01, 6.431e-02, -4.729e-03, 3.142e-05, -6.341e-05, -1.386e-06, 0.0),
    11: (-2.923, -1.425e-01, 6.444e-02, -2.211e-02, 4.792e-03, -5.929e-04, 3.279e-05, -2.846e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9494773B2/embodiment-6")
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

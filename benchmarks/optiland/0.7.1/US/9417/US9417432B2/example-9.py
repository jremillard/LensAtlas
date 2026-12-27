"""US9417432B2/example-9: miniature camera lens, 5 elements, 4.564 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.564 / 2.04
HALF_FIELD = 39.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.35, None),  # 1: stop
    (1.984, 0.66, (1.5438, 55.57)),
    (-26.272, 0.064, None),
    (4.609, 0.2, (1.6349, 23.97)),
    (1.854, 0.533, None),  # 5
    (17.177, 0.842, (1.5348, 55.66)),
    (-14.223, 0.533, None),
    (100.0, 0.509, (1.5348, 55.66)),
    (-2.431, 0.651, None),
    (-16.367, 0.5, (1.5348, 55.66)),  # 10
    (1.8, 0.32, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.532, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 9.373e-03, -9.14e-03, 1.778e-02, -8.929e-03, 2.285e-03, 0.0, 0.0),
    3: (0.0, 2.497e-02, 2.119e-02, -1.839e-02, -6.421e-04, 1.041e-03, 0.0, 0.0),
    4: (0.0, -1.037e-01, 1.643e-01, -1.476e-01, 5.17e-02, -7.764e-03, 0.0, 0.0),
    5: (0.0, -1.312e-01, 1.696e-01, -1.285e-01, 4.25e-02, -2.368e-03, 0.0, 0.0),
    6: (0.0, -4.321e-02, 2.798e-02, -2.11e-02, 1.253e-02, -2.199e-03, 0.0, 0.0),
    7: (0.0, -3.338e-02, -2.933e-02, 2.487e-02, -1.085e-02, 2.199e-03, 0.0, 0.0),
    8: (0.0, 4.173e-02, -4.588e-02, 1.638e-02, -4.309e-03, 5.012e-04, 0.0, 0.0),
    9: (-5.419, 5.114e-02, -3.014e-02, 7.383e-03, -4.408e-04, -7.65e-05, 8.375e-06, 0.0),
    10: (0.0, -1e-01, 1.388e-02, 5.371e-03, -1.929e-03, 2.569e-04, -1.628e-05, 4.087e-07),
    11: (-6.142, -6.715e-02, 2.141e-02, -4.918e-03, 7.725e-04, -8.051e-05, 4.862e-06, -1.24e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9417432B2/example-9")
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

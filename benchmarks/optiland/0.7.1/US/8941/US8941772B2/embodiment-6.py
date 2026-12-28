"""US8941772B2/embodiment-6: miniature camera lens, 4 elements, 1.78 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.78 / 2.44
HALF_FIELD = 38.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16, None),  # 1: stop
    (0.507, 0.277, (1.5346, 56.16)),
    (0.594, 0.11, None),
    (0.857, 0.207, (1.5346, 56.16)),
    (1.165, 0.192, None),  # 5
    (-1.725, 0.363, (1.5346, 56.16)),
    (-0.417, 0.02, None),
    (-1.969, 0.223, (1.5346, 56.16)),
    (0.701, 0.15, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 0.341, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.9355, 8.224e-01, 5.696e+00, -2.885e+01, 2.376e+02, 0.0, 0.0, 0.0),
    3: (1.82, -8.873e-01, 9.455e+00, -1.696e+02, 1.032e+03, 0.0, 0.0, 0.0),
    4: (-2.673, -6.599e-02, -3.034e-01, -6.686e+01, 3.728e+02, 0.0, 0.0, 0.0),
    5: (4.633, 9.438e-02, -2.144e+00, -2.605e+01, 7.152e+01, -1.369e+02, 0.0, 0.0),
    6: (-4.833, -6.442e-02, 3.103e+00, 5.603e+01, -7.936e+02, 4.579e+03, -1.254e+04, 1.292e+04),
    7: (-4.106, -1.313e+00, 8.23e+00, -1.387e+01, 9.499e+00, 9.565e+01, -3.857e+02, 3.878e+02),
    8: (0.0, -6.242e-01, 2.69e+00, -2.486e+00, -1.369e-01, 1.515e-01, 1.839e+00, -1.218e+00),
    9: (-15.47, -1.07e+00, 2.669e+00, -5.709e+00, 8.121e+00, -7.032e+00, 2.976e+00, -2.847e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8941772B2/embodiment-6")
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

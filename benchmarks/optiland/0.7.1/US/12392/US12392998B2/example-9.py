"""US12392998B2/example-9: wide-angle lens, 4 elements, 0.226 mm, f/2.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 0.226 / 2.94
HALF_FIELD = 59.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, (1.5168, 64.2)),  # 1
    (INF, 0.045, (1.52, 47)),
    (-0.9279, 0.098, (1.63, 24)),
    (0.2679, 0.063, None),
    (INF, 0.1, (1.5168, 64.2)),  # 5
    (INF, 0.052, (1.52, 47)),  # 6: stop
    (-0.4292, 0.03, None),
    (INF, 0.1, (1.5168, 64.2)),
    (INF, 0.137, (1.52, 47)),
    (-0.1556, 0.078, None),  # 10
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.02, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (7.92526, 3.22132e+02, -2.77789e+04, 2.38806e+06, -1.15657e+08, 2.23681e+09),
    4: (-47.8602, 2.95948e+02, -3.70873e+04, 2.68637e+06, -9.25452e+07, 1.17487e+09),
    7: (15.4987, 9.83713e+00, 2.85516e+04, -1.48153e+07, 3.03313e+09, -2.24996e+11),
    10: (-6.25306, -8.76883e+01, 2.41107e+03, 1.26015e+04, -2.77019e+06, 5.18753e+07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12392998B2/example-9")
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

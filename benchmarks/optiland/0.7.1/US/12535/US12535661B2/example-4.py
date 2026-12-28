"""US12535661B2/example-4: camera lens, 8 elements, 12.771 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 12.771 / 1.3
HALF_FIELD = 32.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (-18.944, 0.6, (1.56732, 42.8)),  # 1
    (64.073, 0.1, None),
    (10.234, 1.24, (2.001, 29.1)),
    (15.665, 2.72, None),
    (INF, -0.91, None),  # 5: stop
    (13.321, 2.38, (1.85135, 40.1)),
    (-38.3, 0.1, None),
    (33.773, 2.53, (1.72916, 54.7)),
    (-10.143, 0.36, (1.89286, 20.4)),
    (14.0, 1.36, None),  # 10
    (-68.406, 0.43, (1.51742, 52.4)),
    (12.849, 3.35, (1.95375, 32.3)),
    (-20.435, 4.12, None),
    (72.982, 1.2, (1.5311, 55.9)),
    (9.258, 1.12, None),  # 15
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.43, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.62447e-04, -5.91901e-07, 4.11336e-08, 0.0, 0.0),
    7: (0.0, 1.05526e-04, 1.2047e-07, 3.93658e-08, 0.0, 0.0),
    14: (0.0, -3.92508e-03, 8.56282e-05, -6.61534e-07, -4.48628e-09, 0.0),
    15: (0.0, -3.19957e-03, 7.24731e-05, -1.35769e-06, 1.87146e-08, -1.3039e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12535661B2/example-4")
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

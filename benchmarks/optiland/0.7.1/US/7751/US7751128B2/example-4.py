"""US7751128B2/example-4: wide-angle lens, 3 elements, 1.75 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.75 / 2.8
HALF_FIELD = 59.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.022, 0.9, (1.56384, 60.31)),  # 1
    (2.43, 2.57, None),
    (-7.891, 2.49, (1.5834, 30.23)),
    (-2.422, 0.95, None),
    (INF, 1.13, None),  # 5: stop
    (-7.096, 1.23, (1.53048, 55.72)),
    (-1.678, 1.5, None),
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 1.25, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.83284582269e-03, -1.50309906163e-03, -3.82672855462e-05, -1.22661405434e-05),
    4: (0.0, 3.18548919457e-02, -8.38462795765e-03, 1.85086078788e-03, -1.24996557582e-04),
    6: (0.0, -1.49201913318e-02, 3.49996648698e-02, 1.86898701976e-02, -8.97501174907e-03),
    7: (0.0, 2.43609118166e-02, 2.23380973414e-02, -8.44594945275e-03, 8.67068171877e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7751128B2/example-4")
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

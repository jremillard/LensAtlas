"""US10983308B2/example-6: camera lens, 4 elements, 3.38 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.38 / 1.99
HALF_FIELD = 36.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.5772, 1.0, (1.6393, 44.9)),  # 1
    (2.5907, 4.9, None),
    (INF, 0.3, None),  # 3: stop
    (3.8221, 4.0, (1.59201, 67)),
    (-6.1818, 0.1, None),  # 5
    (5.1774, 2.0, (1.59349, 67)),
    (-4.4485, 0.1, None),
    (-3.986, 1.5, (1.84666, 23.8)),
    (6.8981, 1.4345, None),
    (INF, 0.7, (1.5168, 64.1)),  # 10
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.140809, -6.95165e-04, 1.01462e-04, 2.86248e-05, -4.81581e-06, -6.73104e-07, 4.45934e-08),
    5: (-9.26963, 8.17404e-04, 4.6616e-04, -5.12519e-05, 2.80953e-05, 9.69853e-07, -6.4677e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10983308B2/example-6")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

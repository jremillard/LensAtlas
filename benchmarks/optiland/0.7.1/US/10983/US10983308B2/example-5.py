"""US10983308B2/example-5: camera lens, 4 elements, 3.39 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.39 / 1.99
HALF_FIELD = 36.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.8076, 1.0, (1.63854, 55.4)),  # 1
    (2.7362, 5.5, None),
    (INF, 0.3, None),  # 3: stop
    (3.6847, 3.9, (1.55332, 71.7)),
    (-6.1678, 0.1, None),  # 5
    (5.2259, 2.05, (1.59349, 67)),
    (-4.3264, 0.075, None),
    (-3.925, 1.45, (1.80518, 25.5)),
    (6.077, 1.4804, None),
    (INF, 0.7, (1.5168, 64.1)),  # 10
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.136753, -6.77628e-04, 5.02571e-05, 2.90234e-05, -2.13743e-06, -4.12303e-07, -5.00323e-08),
    5: (-10.3937, 8.20316e-04, 4.21977e-04, -3.73703e-05, 3.04891e-05, 7.47551e-07, -6.98262e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10983308B2/example-5")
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

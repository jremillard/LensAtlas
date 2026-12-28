"""US7940478B2/example-1-2: camera lens, 5 elements, 14.26 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 14.26 / 2.88
HALF_FIELD = 31.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.8261, 0.9, (1.6779, 54.89)),  # 1
    (5.0108, 0.65, None),
    (7.0263, 1.85, (1.883, 40.76)),
    (23.3567, 0.7, None),
    (INF, 1.4, None),  # 5
    (INF, 1.8508, None),  # 6: stop
    (INF, 1.0, None),
    (-5.0661, 0.9, (1.8081, 22.76)),
    (-14.631, 2.7, (1.755, 52.32)),
    (-6.3977, 0.2, None),  # 10
    (23.5294, 2.7, (1.58913, 61.16)),
    (-21.4493, 10.1792, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 1.5, None),
    (INF, 1.87, (1.51633, 64.14)),  # 15
    (INF, 0.4, None),
    (INF, 0.7, (1.51633, 64.14)),
    (INF, 0.506823, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8723, 4.8479e-04, 5.6078e-06, 1.1439e-07, 2.6889e-09),
    12: (-6.6807, 6.6823e-05, -6.856e-08, 2.3185e-08, -3.6236e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7940478B2/example-1-2")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

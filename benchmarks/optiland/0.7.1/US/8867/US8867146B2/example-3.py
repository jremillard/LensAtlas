"""US8867146B2/example-3: camera lens, 5 elements, 36.05 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 36.05 / 2.91
HALF_FIELD = 31.495

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.2747, 2.1, (1.6779, 54.89)),  # 1
    (14.111, 2.0, None),
    (19.7895, 2.65, (1.883, 40.76)),
    (79.4375, 0.7, None),
    (INF, 3.6, None),  # 5
    (INF, 4.2323, None),  # 6: stop
    (INF, 3.27, None),
    (-11.4798, 1.95, (1.8081, 22.76)),
    (-26.9229, 5.3, (1.755, 52.32)),
    (-14.6124, 0.2, None),  # 10
    (147.415, 4.5, (1.59319, 67.87)),
    (-34.8052, 37.6932, None),
    (INF, 2.11, (1.5168, 64.11)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.2287, -6.284e-05, -1.0445e-06, 1.1115e-08, -2.0188e-10),
    12: (-5.4403, -6.148e-06, 2.4888e-08, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8867146B2/example-3")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

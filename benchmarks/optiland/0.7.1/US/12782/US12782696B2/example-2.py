"""US12782696B2/example-2: camera lens, 8 elements, 75.907 mm, f/1.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 75.907 / 1.48
HALF_FIELD = 16.098

ROWS = [  # radius, thickness, (index, Abbe number)
    (67.917, 8.4, (1.90109, 42.85)),  # 1
    (605.0464, 0.626, None),
    (57.7434, 5.238, (1.75002, 58.39)),
    (123.4468, 6.739, None),
    (-911.579, 1.8, (1.84666, 23.78)),  # 5
    (41.5245, 9.001, None),
    (INF, 2.508, None),  # 7: stop
    (57.6803, 5.163, (1.8042, 46.5)),
    (8704.3538, 3.684, None),
    (-941.887, 1.297, (1.48749, 70.44)),  # 10
    (35.8899, 20.137, None),
    (INF, 4.57, None),
    (66.3026, 14.412, (1.9968, 42.77)),
    (-40.6808, 1.7, (1.5927, 35.45)),
    (-97.2186, 4.313, None),  # 15
    (-42.8945, 1.85, (1.84666, 23.78)),
    (-197.4151, 18.619, None),
    (INF, 2.5, (1.51633, 64.15)),
    (INF, 1.025, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 3.24697e-07, -3.57689e-09, 1.79819e-11, -2.44845e-14),
    16: (0.0, -5.10314e-07, 6.84468e-09, -1.48313e-11, 1.23711e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12782696B2/example-2")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

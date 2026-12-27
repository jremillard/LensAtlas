"""US8867146B2/example-4: camera lens, 5 elements, 36.05 mm, f/2.91. Optiland 0.7.1.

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
    (31.7806, 1.8, (1.6935, 53.18)),  # 1
    (14.0003, 2.0, None),
    (19.5039, 2.25, (1.883, 40.76)),
    (69.7968, 0.68, None),
    (INF, 4.71, None),  # 5
    (INF, 4.0386, None),  # 6: stop
    (INF, 3.27, None),
    (-11.5058, 1.95, (1.8081, 22.76)),
    (-25.1369, 5.3, (1.755, 52.32)),
    (-14.6493, 0.2, None),  # 10
    (124.7523, 4.51, (1.59319, 67.87)),
    (-35.9919, 37.6981, None),
    (INF, 2.1, (1.5168, 64.11)),
    (INF, 1.0, (2, 14.0003)),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.055, -5.5801e-05, -9.334e-07, 9.287e-09, -1.5473e-10),
    12: (-5.187, -4.0077e-06, 1.9288e-08, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8867146B2/example-4")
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

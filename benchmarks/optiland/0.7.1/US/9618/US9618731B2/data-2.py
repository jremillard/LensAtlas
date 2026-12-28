"""US9618731B2/data-2: wide-angle lens, 6 elements, 2.68 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.68 / 2.88
HALF_FIELD = 49.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.642, 0.6, (1.7725, 49.6)),  # 1
    (3.333, 1.66, None),
    (10.527, 0.45, (1.6779, 50.7)),
    (2.451, 1.34, None),
    (121.448, 0.96, (1.883, 40.8)),  # 5
    (-8.849, 1.0, None),
    (INF, 1.8, None),  # 7: stop
    (10.187, 2.11, (1.59201, 67)),
    (-3.357, 0.09, None),
    (8.738, 2.2, (1.48749, 70.2)),  # 10
    (-4.25, 0.46, (1.89286, 20.4)),
    (-60.727, 2.65, None),
    (INF, 0.2, (1.51633, 64.1)),
    (INF, 1.03, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -2.54592e-03, 1.09793e-04, 0.0),
    9: (0.0, 2.97969e-03, -4.04537e-05, 2.97203e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9618731B2/data-2")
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

"""US12455431B2/example-2: wide-angle lens, 9 elements, 7.721 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 7.721 / 2.88
HALF_FIELD = 45.746

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.072, 0.4, (1.59522, 67.7)),  # 1
    (3.851, 2.66, None),
    (-8.092, 0.4, (1.51823, 58.9)),
    (6.019, 1.9, (1.816, 46.6)),
    (-12.534, 1.19, None),  # 5
    (INF, 1.0, None),  # 6: stop
    (4.224, 2.11, (1.437, 95.1)),
    (58.578, 0.1, None),
    (6.033, 1.47, (1.497, 81.6)),
    (-29.754, 0.4, (1.75211, 25)),  # 10
    (8.536, 0.82, None),
    (23.704, 0.5, (1.85135, 40.1)),
    (200.01, 1.4, None),
    (-17.843, 0.4, (1.816, 46.6)),
    (77.842, 2.65, None),  # 15
    (24.815, 2.89, (1.85135, 40.1)),
    (-62.373, 0.5, None),
    (INF, 0.59, (1.51633, 64.1)),
    (INF, 0.71, None),
    (INF, 0.5, (1.51633, 64.1)),  # 20
    (INF, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -2.25054e-03, -7.6082e-04, -1.64662e-05, 0.0),
    13: (0.0, 1.38431e-03, -6.2538e-04, -1.06729e-05, 4.98781e-06),
    16: (0.0, 2.93176e-04, -4.11486e-06, 8.3965e-08, -6.67871e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12455431B2/example-2")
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

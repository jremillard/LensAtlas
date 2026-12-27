"""US10481370B2/example-2: camera lens, 7 elements, 1 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 2.88
HALF_FIELD = 38.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.9066, 0.0649, (1.51823, 58.82)),  # 1
    (0.462, 0.2947, None),
    (0.7074, 0.1433, (1.6968, 55.52)),
    (2.5953, 0.0135, None),
    (1.3629, 0.1541, (1.816, 46.59)),  # 5
    (-0.7481, 0.0433, (1.57501, 41.51)),
    (2.1228, 0.0973, None),
    (INF, 0.119, None),  # 8: stop
    (-0.7083, 0.0433, (1.72825, 28.38)),
    (0.9639, 0.1244, (1.816, 46.59)),  # 10
    (-1.2224, 0.0108, None),
    (-2.0546, 0.1081, (1.77377, 47.18)),
    (-0.8955, 0.8, None),
    (INF, 0.0508, (1.5168, 64.2)),
    (INF, 0.0703, None),  # 15
    (INF, 0.0378, (1.5168, 64.2)),
    (INF, 0.0822, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 8.04902e-01, 2.78398e+00, 5.02025e+00),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10481370B2/example-2")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

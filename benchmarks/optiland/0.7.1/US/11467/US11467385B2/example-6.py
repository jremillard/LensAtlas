"""US11467385B2/example-6: camera lens, 15 elements, 87.58 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 87.58 / 2.92
HALF_FIELD = 13.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (500.0, 3.41, (1.59282, 68.6)),  # 1
    (-157.319, 0.1, None),
    (50.189, 5.3, (1.72916, 54.7)),
    (-986.012, 1.29, None),
    (-219.904, 1.06, (1.92286, 20.9)),  # 5
    (228.546, 0.03, None),
    (117.713, 1.36, (2.00069, 25.5)),
    (49.166, -0.07, None),
    (41.015, 6.89, (1.59522, 67.7)),
    (-83.063, 0.61, None),  # 10
    (1295.851, 0.94, (1.816, 46.6)),
    (29.227, 5.23, None),
    (-55.392, 0.63, (1.6935, 50.8)),
    (29.582, 4.14, (1.92286, 20.9)),
    (539.95, 28.36, None),  # 15
    (INF, 1.79, None),  # 16: stop
    (106.286, 5.53, (1.59522, 67.7)),
    (-43.684, 3.02, None),
    (62.655, 6.12, (1.59522, 67.7)),
    (-30.037, 0.94, (2.00069, 25.5)),  # 20
    (-54.423, 0.97, None),
    (-42.852, 1.08, (1.59282, 68.6)),
    (40.106, 20.65, None),
    (-181.857, 4.82, (1.6993, 51.1)),
    (-34.638, 37.8, None),  # 25
    (-66.535, 1.19, (2.00069, 25.5)),
    (94.11, 1.29, None),
    (94.11, 3.22, (1.48749, 70.2)),
    (-300.0, 12.27, None),
    (INF, 1.5, (1.51633, 64.1)),  # 30
    (INF, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 2.58513e-06, -4.47243e-10, 1.68012e-12),
    18: (0.0, 9.95902e-07, -3.39682e-11, -1.43118e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11467385B2/example-6")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

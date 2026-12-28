"""US11467385B2/example-7: camera lens, 13 elements, 100 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 100 / 2.92
HALF_FIELD = 12.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.145, 5.0, (1.43875, 94.9)),  # 1
    (-681.596, 2.0, (1.65412, 39.7)),
    (60.273, 14.84, None),
    (41.198, 5.9, (1.883, 40.8)),
    (-591.996, 0.11, None),  # 5
    (48.387, 1.11, (1.963, 24.1)),
    (24.644, 7.2, (1.59522, 67.7)),
    (-440.997, 0.82, None),
    (-262.028, 1.11, (1.6516, 58.5)),
    (16.355, 4.56, (1.8081, 22.8)),  # 10
    (27.78, 3.29, None),
    (INF, 0.36, None),
    (INF, 0.79, None),  # 13: stop
    (-406.85, 0.8, (1.618, 63.3)),
    (46.406, 14.96, None),  # 15
    (105.635, 1.38, (1.85896, 22.7)),
    (24.111, 8.22, (1.8919, 37.1)),
    (-39.767, 1.46, None),
    (103.411, 1.18, (1.963, 24.1)),
    (32.474, 14.43, None),  # 20
    (-25.796, 4.5, (1.9165, 31.6)),
    (-78.407, 0.19, None),
    (-323.723, 8.89, (1.72825, 28.5)),
    (-29.595, 29.07, None),
    (INF, 1.5, (1.51633, 64.1)),  # 25
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -2.44854e-06, -1.4586e-09, -3.67049e-12),
    16: (0.0, -8.81694e-06, -2.05356e-09, -7.4775e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11467385B2/example-7")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

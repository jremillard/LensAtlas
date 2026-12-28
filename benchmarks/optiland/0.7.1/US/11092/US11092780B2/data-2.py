"""US11092780B2/data-2: camera lens, 14 elements, 86.49 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 86.49 / 1.24
HALF_FIELD = 14.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.115, 15.69, (1.618, 63.4)),  # 1
    (-152.895, 3.0, (1.72047, 34.7)),
    (113.337, 15.35, None),
    (65.863, 5.62, (1.92286, 20.9)),
    (132.242, 0.3, None),  # 5
    (40.939, 11.07, (1.497, 81.5)),
    (212.154, 6.75, None),
    (77.288, 2.5, (1.85478, 24.8)),
    (28.272, 10.51, None),
    (INF, 4.47, None),  # 10: stop
    (-88.71, 1.5, (1.85478, 24.8)),
    (35.954, 8.92, (1.883, 40.8)),
    (-70.824, 2.52, None),
    (-48.997, 1.7, (1.54072, 47.2)),
    (57.367, 1.0, (1.60401, 29.8)),  # 15
    (78.562, 6.96, (1.95375, 32.3)),
    (-75.388, 1.95, None),
    (205.477, 7.0, (1.95375, 32.3)),
    (-47.148, 2.2, (1.62004, 36.3)),
    (100.153, 5.3, None),  # 20
    (-52.471, 1.65, (1.68893, 31.1)),
    (245.99, 0.2, None),
    (97.12, 3.8, (1.90043, 37.4)),
    (-730.839, 12.23, None),
    (INF, 2.3, (1.51633, 64.1)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -2.32991e-06, -2.41632e-10, 2.73963e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092780B2/data-2")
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

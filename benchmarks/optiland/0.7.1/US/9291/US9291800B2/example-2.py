"""US9291800B2/example-2: wide-angle lens, 7 elements, 3 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3 / 1.85
HALF_FIELD = 48.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.866, 0.8, (1.72916, 54.7)),  # 1
    (4.803, 1.11, None),
    (5.693, 0.8, (1.55332, 71.7)),
    (2.442, 5.21, None),
    (35.65, 1.87, (1.90366, 31.3)),  # 5
    (-10.719, 2.79, None),
    (INF, 1.98, None),  # 7: stop
    (29.399, 0.8, (1.92286, 18.9)),
    (5.765, 2.82, (1.55332, 71.7)),
    (-9.831, 0.15, None),  # 10
    (24.395, 1.69, (1.51633, 64.1)),
    (-22.065, 0.1, None),
    (9.534, 1.91, (1.7725, 49.6)),
    (132.428, 3.99, None),
    (INF, 0.5, (1.51633, 64.1)),  # 15
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.949449, 1.49704e-03, -1.99514e-04, 1.10616e-05, -3.91278e-07, 6.43519e-09),
    4: (-0.917463, 4.58466e-03, -4.11385e-04, 3.09367e-05, -2.81263e-06, 9.70174e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9291800B2/example-2")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

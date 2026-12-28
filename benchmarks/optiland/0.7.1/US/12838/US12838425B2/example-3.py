"""US12838425B2/example-3: camera lens, 12 elements, 24.34 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 24.34 / 1.8
HALF_FIELD = 37.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (68.591, 1.3, (1.8515, 40.8)),  # 1
    (23.921, 8.81, None),
    (216.106, 1.22, (1.497, 81.5)),
    (23.0, 8.95, (1.883, 40.8)),
    (224.462, 0.19, None),  # 5
    (34.721, 1.99, (2.001, 29.1)),
    (44.344, 0.19, None),
    (44.356, 1.99, (1.497, 81.5)),
    (25.687, 8.59, None),
    (21.924, 1.29, (1.497, 81.5)),  # 10
    (15.85, 7.1, None),
    (INF, 3.74, None),  # 12: stop
    (-55.083, 8.57, (1.497, 81.5)),
    (-15.165, 1.16, (1.85478, 24.8)),
    (-28.994, 7.49, None),  # 15
    (55.8, 11.13, (1.497, 81.5)),
    (-30.538, 2.01, None),
    (181.35, 5.25, (1.804, 46.5)),
    (-68.044, 2.41, None),
    (123.519, 10.33, (1.804, 46.5)),  # 20
    (-26.172, 1.2, (1.6134, 44.3)),
    (23.632, 23.58, None),
    (INF, 1.0, (1.51633, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, -4.84049e-06, 6.66659e-09, -9.57538e-11, 3.49919e-13, -7.42226e-16),
    19: (0.0, 6.01015e-06, 5.60753e-09, -4.96845e-11, 1.97676e-13, -4.44356e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12838425B2/example-3")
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
# From surface 22, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[21:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

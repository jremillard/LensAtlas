"""US7692874B2/example-7: miniature camera lens, 3 elements, 3.48 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.48 / 2.8
HALF_FIELD = 38.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.24, None),  # 1: stop
    (2.323, 0.94, (1.52559, 56.45)),
    (-1.684, 0.25, None),
    (-0.771, 0.48, (1.58393, 30.21)),
    (-1.418, 0.71, None),  # 5
    (1.647, 0.65, (1.52559, 56.45)),
    (1.42, 0.5, None),
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 0.54, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.373, -6.48922e-02, -7.14622e-02, -3.64287e-02, 6.17409e-02),
    3: (0.0, -4.68358e-02, 2.92909e-02, 2.90073e-02, -8.75951e-03),
    4: (-1.002, 4.06561e-01, -1.21298e-02, -2.79473e-02, 3.67448e-03),
    5: (-0.959, 2.538e-01, 6.85022e-02, -5.74446e-02, 1.1539e-02),
    6: (-5.072, -2.83124e-02, -1.16295e-02, 3.75786e-03, -3.02246e-04),
    7: (-4.453, -2.25374e-02, -7.90523e-03, 2.0471e-03, -1.94628e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7692874B2/example-7")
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
# From surface 7, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[6:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

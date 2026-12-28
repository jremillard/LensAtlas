"""US7692874B2/example-6: miniature camera lens, 3 elements, 3.59 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.59 / 2.8
HALF_FIELD = 37.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.3, None),  # 1: stop
    (2.745, 1.25, (1.53071, 55.69)),
    (-2.086, 0.28, None),
    (-0.972, 0.62, (1.63493, 23.9)),
    (-1.6, 0.29, None),  # 5
    (1.711, 0.96, (1.53071, 55.69)),
    (1.307, 0.8, None),
    (INF, 0.55, (1.51633, 64.14)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-5.0, -3.65347e-03, -2.48862e-02, -2.20502e-02),
    3: (-5.0, -9.48178e-02, -4.58479e-03, 0.0),
    4: (-2.831, 2.18773e-02, 2.63702e-02, 0.0),
    5: (-0.91, 1.05916e-01, 1.59999e-02, 6.98342e-04),
    6: (-5.0, -5.524e-02, 3.02948e-03, 0.0),
    7: (-3.786, -3.16572e-02, 4.68703e-03, -4.22895e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7692874B2/example-6")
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

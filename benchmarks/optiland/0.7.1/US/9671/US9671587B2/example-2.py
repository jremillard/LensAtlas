"""US9671587B2/example-2: miniature camera lens, 4 elements, 4.12 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.12 / 1.9
HALF_FIELD = 35.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.387, None),  # 1: stop
    (1.611, 0.763, (1.544, 55.57)),
    (-10.607, 0.029, None),
    (-90.0, 0.19, (1.635, 23.91)),
    (2.765, 0.436, None),  # 5
    (INF, 0.611, (1.535, 56.16)),
    (INF, 0.461, None),
    (-15.593, 0.499, (1.544, 55.57)),
    (-1.287, 0.33, None),
    (-4.102, 0.397, (1.535, 56.16)),  # 10
    (1.583, 0.23, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.697, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.2568, 3.935e-04, -7.359e-03, -8.083e-03, -4.672e-03, 1.951e-02, -1.568e-02),
    3: (0.0, -7.719e-02, 3.516e-01, -6.794e-01, 8.398e-01, -6.098e-01, 1.774e-01),
    4: (0.0, -1.91e-01, 6.296e-01, -9.878e-01, 1.121e+00, -7.857e-01, 2.355e-01),
    5: (-4.688, -1.032e-01, 3.274e-01, -3.343e-01, 2.949e-01, -1.589e-01, 5.025e-02),
    6: (0.0, -1.478e-01, 1.017e-02, -4.083e-02, 7.088e-02, -2.733e-02, 0.0),
    7: (0.0, -1.083e-01, -3.465e-03, -1.153e-02, 1.421e-02, 0.0, 0.0),
    8: (0.0, 1.64e-02, -6.561e-03, -2.031e-02, 7.328e-03, -1.084e-03, 0.0),
    9: (-4.616, -1.674e-03, 4.337e-02, -3.028e-02, 6.221e-03, -3.462e-04, 0.0),
    10: (0.0, -5.63e-02, 9.14e-03, 2.745e-03, -6.31e-04, 3.133e-05, 0.0),
    11: (-10.45, -7.074e-02, 2.387e-02, -6.641e-03, 1.006e-03, -7.712e-05, 2.355e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9671587B2/example-2")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

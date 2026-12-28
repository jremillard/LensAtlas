"""US9575288B2/example-1: miniature camera lens, 5 elements, 2.87 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.87 / 2.43
HALF_FIELD = 38.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.194, 0.407, (1.544, 55.57)),
    (-6.81, 0.025, None),
    (93.011, 0.23, (1.635, 23.97)),
    (1.871, 0.245, None),  # 5
    (6.326, 0.299, (1.544, 55.57)),
    (7.112, 0.259, None),
    (-15.208, 0.391, (1.544, 55.57)),
    (-1.18, 0.293, None),
    (-25.466, 0.307, (1.535, 56.16)),  # 10
    (1.083, 0.13, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.552, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.874e-02, -1.916e-01, 5.894e-01, -1.646e+00, 0.0, 0.0, 0.0),
    3: (0.0, 1.756e-01, -3.582e-01, -9.637e-01, 1.218e+00, 0.0, 0.0, 0.0),
    4: (0.0, 1.767e-01, 2.466e-01, -2.274e+00, 3.332e+00, 0.0, 0.0, 0.0),
    5: (5.002, -7.087e-02, 3.872e-01, -7.482e-01, 3.652e-01, 0.0, 0.0, 0.0),
    6: (0.0, -3.749e-01, 2.033e-01, 3.965e-01, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -4.213e-01, 1.708e-01, -4.162e-01, 8.669e-01, -5.005e-02, 0.0, 0.0),
    8: (0.0, 9.612e-02, -2.777e-01, -3.864e-02, 0.0, 0.0, 0.0, 0.0),
    9: (-7.504, 3.88e-03, 3.753e-01, -6.196e-01, 3.683e-01, -8.31e-02, 0.0, 0.0),
    10: (26.44, -3.392e-01, 2.261e-01, -6.696e-02, 8.6e-03, 0.0, 0.0, 0.0),
    11: (-7.8, -2.245e-01, 1.474e-01, -7.869e-02, 2.247e-02, -3.352e-03, 1.549e-04, 2.749e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9575288B2/example-1")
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

"""US9880372B2/example-5: wide-angle lens, 5 elements, 3.05 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.05 / 2.44
HALF_FIELD = 45.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.017, None),  # 1: stop
    (2.474, 0.533, (1.535, 56.16)),
    (-3.138, 0.238, None),
    (-1.794, 0.244, (1.614, 25.58)),
    (-11.347, 0.082, None),  # 5
    (10.434, 0.299, (1.544, 55.57)),
    (-13.62, 0.183, None),
    (-2.773, 0.435, (1.544, 55.57)),
    (-0.995, 0.421, None),
    (3.276, 0.455, (1.535, 56.16)),  # 10
    (0.922, 0.37, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.624, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.109e-01, -1.393e-01, 1.383e-02, -6.947e-01, 2.516e-01, 0.0, 0.0),
    3: (0.0, -2.716e-01, -9.857e-02, 1.198e-01, -1.389e-01, 2.724e-01, -5.679e-01, 0.0),
    4: (0.0, -2.814e-01, 4.345e-01, 9.541e-02, -8.646e-02, -2.537e-01, 1.48e-01, 0.0),
    5: (0.0, -1.427e-01, 2.745e-01, 2.053e-02, -2.779e-01, 1.532e-01, -3.808e-02, 0.0),
    6: (0.0, -1.275e-01, -3.301e-02, 2.281e-01, -1.818e-01, 5.137e-02, -1.413e-02, 0.0),
    7: (0.0, -1.297e-01, 4.059e-02, 1.561e-02, 5.678e-03, -7.109e-04, 3.141e-03, 0.0),
    8: (0.0, 2.882e-02, 1.436e-02, 5.927e-04, 2.628e-03, 5.265e-04, -2.717e-03, 0.0),
    9: (-0.8525, 2.302e-01, -1.341e-01, 1.206e-01, -5.324e-02, 1.427e-02, 3.938e-03, -3.148e-03),
    10: (0.0, -1.68e-01, 4.289e-02, -2.504e-02, 1.249e-02, -3.042e-03, 4.838e-04, -4.713e-05),
    11: (-4.018, -9.001e-02, 3.44e-02, -1.217e-02, 3.018e-03, -5.148e-04, 5.112e-05, -2.124e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9880372B2/example-5")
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

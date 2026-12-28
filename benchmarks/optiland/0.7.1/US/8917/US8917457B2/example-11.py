"""US8917457B2/example-11: miniature camera lens, 4 elements, 4.096 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.096 / 2.4
HALF_FIELD = 35.877

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.061, None),  # 1: stop
    (1.783, 0.497, (1.53048, 55.72)),
    (-705.728, 0.05, None),
    (2.173, 0.204, (1.632, 23.41)),
    (1.29, 1.041, None),  # 5
    (32.794, 0.673, (1.5447, 56.15)),
    (-2.897, 0.823, None),
    (2.117, 0.493, (1.53048, 55.72)),
    (1.044, 0.575, None),
    (INF, 0.3, (1.51633, 64.14)),  # 10
    (INF, 0.193, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.42324, 6.9914e-03, -1.169e-02, 1.0573e-02, 1.3862e-02, 4.185e-03, -2.3573e-03, 0.0),
    3: (50.0, 3.7893e-02, -6.1868e-02, 9.052e-02, -1.7986e-05, 1.435e-02, -1.8891e-02, 0.0),
    4: (-5.9167, -5.7113e-02, -4.6979e-02, 9.4007e-02, 7.3076e-03, -1.471e-02, -1.9858e-02, 0.0),
    5: (-2.9203, -1.003e-02, 2.3572e-02, -1.8571e-02, 6.2285e-02, -2.7352e-02, -4.9821e-03, 0.0),
    6: (-50.0, 8.995e-03, -1.502e-02, 1.3386e-02, -3.7576e-03, 4.886e-04, -1.4986e-05, 0.0),
    7: (-8.2384, -6.8031e-02, 4.8191e-02, -3.4181e-02, 1.7251e-02, -3.3265e-03, 2.0354e-05, 4.6061e-05),
    8: (-17.814, -1.8346e-01, 3.9447e-02, -2.3698e-03, 2.004e-04, -1.4068e-04, 1.408e-05, 0.0),
    9: (-4.9876, -8.7994e-02, 2.904e-02, -8.1125e-03, 1.4869e-03, -1.4905e-04, 5.9674e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917457B2/example-11")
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

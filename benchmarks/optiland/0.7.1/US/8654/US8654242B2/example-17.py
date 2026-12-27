"""US8654242B2/example-17: miniature camera lens, 4 elements, 4.041 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.041 / 2.88
HALF_FIELD = 36.124

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.004, None),  # 1: stop
    (2.166, 0.667, (1.5447, 56.15)),
    (-9.662, 0.05, None),
    (3.369, 0.3, (1.632, 23.41)),
    (1.504, 0.813, None),  # 5
    (88.347, 0.956, (1.5447, 56.15)),
    (-2.435, 0.559, None),
    (1.709, 0.528, (1.5447, 56.15)),
    (0.997, 0.7, None),
    (INF, 0.3, (1.51633, 64.14)),  # 10
    (INF, 0.324, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.30304, 1.0051e-03, -8.8779e-04, -2.367e-03, 5.6888e-03, 0.0, 0.0, 0.0),
    3: (28.128, 3.9928e-02, -4.0265e-02, 1.0559e-01, -5.8458e-02, 0.0, 0.0, 0.0),
    4: (-19.261, -3.3015e-02, -2.368e-02, 8.6145e-02, -4.1031e-03, -3.3236e-02, 0.0, 0.0),
    5: (-3.6779, -1.3736e-02, 2.6633e-02, -2.5386e-02, 5.1478e-02, -2.7594e-02, 0.0, 0.0),
    6: (23.252, 2.8991e-02, -1.634e-02, 1.2472e-02, -4.3172e-03, 5.919e-04, 0.0, 0.0),
    7: (-8.2051, -8.0791e-02, 6.4742e-02, -3.6155e-02, 1.5863e-02, -3.2747e-03, 7.7253e-05, 4.469e-05),
    8: (-7.3049, -1.3561e-01, 2.9873e-02, -2.5393e-03, 5.2932e-04, -1.921e-04, 2.0635e-05, 0.0),
    9: (-3.4495, -8.815e-02, 2.9371e-02, -7.4753e-03, 1.2352e-03, -1.141e-04, 4.3445e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8654242B2/example-17")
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

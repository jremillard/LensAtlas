"""US8917457B2/example-8: miniature camera lens, 5 elements, 4.088 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3  # not given in the patent
EPD = 4.088 / 2.4
HALF_FIELD = 35.803

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.78, 0.496, (1.5447, 56.15)),  # 1
    (41.952, 0.025, None),
    (INF, 0.075, None),  # 3: stop
    (2.634, 0.239, (1.632, 23.41)),
    (1.407, 0.681, None),  # 5
    (2.215, 0.255, (1.5447, 56.15)),
    (2.413, 0.519, None),
    (-5.003, 0.603, (1.5447, 56.15)),
    (-1.736, 0.25, None),
    (1.435, 0.474, (1.53048, 55.72)),  # 10
    (0.859, 0.888, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.70481, -1.3313e-02, -8.4362e-03, 1.7965e-03, -1.4921e-03, 0.0, 0.0, 0.0),
    2: (-50.0, -4.4141e-02, 1.7111e-01, -2.1221e-01, 1.0379e-01, 0.0, 0.0, 0.0),
    4: (-24.613, -3.786e-02, 1.7738e-01, -2.1447e-01, 9.2606e-02, 2.1759e-03, 0.0, 0.0),
    5: (-6.1916, 7.0933e-02, 4.9933e-02, -3.2122e-02, -4.2435e-02, 4.862e-02, 0.0, 0.0),
    6: (-8.6217, -4.4078e-03, -1.2443e-02, 1.3738e-02, -4.9632e-03, 3.7169e-04, 0.0, 0.0),
    7: (-9.2416, -4.8397e-03, -1.524e-02, 9.0521e-03, -1.5714e-03, -1.0856e-04, 0.0, 0.0),
    8: (-200.0, -4.4631e-02, 2.7562e-02, -1.1795e-02, 2.4813e-03, -8.0763e-05, 0.0, 0.0),
    9: (-3.6661, -6.8754e-02, 4.3819e-02, -1.874e-02, 1.0075e-02, -2.5813e-03, 2.9099e-05, 5.313e-05),
    10: (-11.587, -1.717e-01, 6.9062e-02, -1.1737e-02, 3.5704e-04, 1.2705e-04, -1.0704e-05, 0.0),
    11: (-4.585, -9.9485e-02, 3.6976e-02, -1.0091e-02, 1.8092e-03, -1.953e-04, 9.3741e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917457B2/example-8")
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

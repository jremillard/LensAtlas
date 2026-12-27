"""US8654242B2/example-4: miniature camera lens, 5 elements, 3.781 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.781 / 2.88
HALF_FIELD = 37.482

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.203, 0.55, (1.5447, 56.15)),
    (-6.447, 0.05, None),
    (3.388, 0.3, (1.632, 23.41)),
    (1.497, 0.649, None),  # 5
    (-231.634, 0.728, (1.5447, 56.15)),
    (-2.374, 0.469, None),
    (-3.121, 0.483, (1.5447, 56.15)),
    (-1.167, 0.229, None),
    (-4.421, 0.4, (1.5447, 56.15)),  # 10
    (1.266, 0.519, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.305, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.069639, 8.2743e-04, -1.9487e-02, 2.3559e-02, -4.9826e-03, 2.4339e-03, -8.3051e-03),
    3: (22.537, 2.69e-02, 8.7462e-03, 1.371e-02, 1.9079e-02, -1.4961e-02, 3.0707e-03),
    4: (-16.249, -8.668e-02, 8.5639e-02, -3.0127e-02, 8.3691e-03, 1.1855e-02, -4.9716e-03),
    5: (-4.9556, -4.1426e-03, 3.2237e-02, -2.673e-02, 2.1868e-02, -9.3368e-03, 3.5305e-03),
    6: (-30.0, -7.0365e-03, 1.8045e-03, 1.5331e-02, -2.4917e-03, -1.3829e-03, 4.6565e-04),
    7: (-2.0568, -2.564e-02, -4.7811e-03, 4.1108e-03, 4.3661e-03, 1.0528e-04, -1.7014e-04),
    8: (2.6216, 2.0248e-02, 1.5794e-02, -5.4001e-03, -4.2137e-03, 3.3777e-03, -8.526e-04),
    9: (-4.8364, -1.6483e-02, 3.7793e-02, -1.1137e-02, 4.8893e-04, -7.5359e-05, 4.5712e-05),
    10: (-4.3417, -6.8871e-02, 2.2296e-02, -6.0629e-04, -7.4334e-04, 1.5202e-04, -9.9989e-06),
    11: (-8.6535, -6.1579e-02, 1.837e-02, -4.0568e-03, 3.625e-04, -8.8422e-06, 1.5622e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8654242B2/example-4")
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

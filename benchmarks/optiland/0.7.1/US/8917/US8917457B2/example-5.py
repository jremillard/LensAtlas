"""US8917457B2/example-5: miniature camera lens, 5 elements, 4.674 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3  # not given in the patent
EPD = 4.674 / 2
HALF_FIELD = 37.635

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.227, 0.506, (1.5447, 56.15)),  # 1
    (-17.428, 0.011, None),
    (INF, 0.081, None),  # 3: stop
    (2.09, 0.174, (1.632, 23.41)),
    (1.313, 0.627, None),  # 5
    (-50.187, 1.689, (1.51731, 66.05)),
    (-2.094, 0.1, None),
    (-1.529, 0.77, (1.5447, 56.15)),
    (-1.278, 0.167, None),
    (10.344, 0.927, (1.5447, 56.15)),  # 10
    (1.329, 1.161, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.7212, 1.2075e-03, -1.5473e-03, 7.3045e-04, -7.7458e-04, 1.0129e-03, -1.2289e-04),
    2: (-50.0, 1.1692e-02, 4.2697e-02, -6.6919e-02, 4.9147e-02, -1.7333e-02, 2.2953e-03),
    4: (-17.665, -1.068e-02, 2.8697e-02, -1.5939e-02, -6.0467e-03, 8.2962e-03, -2.8954e-03),
    5: (-6.2748, 4.1661e-02, -8.3601e-03, 2.9103e-02, -3.0547e-02, 1.407e-02, -2.2202e-03),
    6: (-50.0, -2.8994e-02, 9.8911e-03, -2.2193e-02, 2.4856e-02, -1.6524e-02, 4.311e-03),
    7: (-0.061896, 6.1453e-03, 7.5631e-03, -1.2454e-02, 7.0315e-03, -2.0549e-03, 2.59e-04),
    8: (-2.3013, 2.3444e-02, -1.4759e-02, 5.5224e-03, -1.272e-03, 3.7309e-04, -4.7435e-05),
    9: (-3.5773, -2.2167e-02, 9.3315e-03, -1.7718e-03, 5.5149e-04, -1.4996e-05, -7.829e-06),
    10: (-79.56, -5.685e-02, 5.6706e-03, 6.9664e-04, -1.4444e-04, 1.676e-05, -1.2275e-06),
    11: (-5.9437, -2.8016e-02, 5.3621e-03, -8.949e-04, 9.628e-05, -5.9087e-06, 1.5574e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917457B2/example-5")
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

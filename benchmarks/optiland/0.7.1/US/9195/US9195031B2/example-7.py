"""US9195031B2/example-7: miniature camera lens, 5 elements, 3.4 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.4 / 2.23
HALF_FIELD = 39.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.164, None),  # 1: stop
    (1.566, 0.482, (1.544, 55.57)),
    (89.64, 0.061, None),
    (13.658, 0.228, (1.635, 23.97)),
    (2.183, 0.231, None),  # 5
    (2.358, 0.309, (1.544, 55.57)),
    (3.998, 0.463, None),
    (-3.026, 0.577, (1.544, 55.57)),
    (-0.834, 0.228, None),
    (-18.473, 0.376, (1.535, 56.16)),  # 10
    (1.009, 0.25, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.767, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.2473, -1.623e-02, -5.495e-02, 2.305e-02, -1.171e-01, 3.174e-01, -4.319e-01),
    3: (0.0, -2.286e-01, 1.042e+00, -2.956e+00, 4.726e+00, -4.759e+00, 2.069e+00),
    4: (0.0, -3.276e-01, 1.669e+00, -4.227e+00, 6.548e+00, -6.6e+00, 3.101e+00),
    5: (-9.169, -1.177e-01, 8.082e-01, -1.409e+00, 1.594e+00, -1.433e+00, 6.806e-01),
    6: (0.0, -2.18e-01, 1.315e-01, -9.956e-02, 1.815e-01, -1.033e-01, 0.0),
    7: (0.0, -8.966e-02, -1.463e-02, -5.97e-02, 7.27e-02, 0.0, 0.0),
    8: (0.0, -1.524e-02, 6.179e-02, -2.572e-02, -4.389e-02, 1.874e-02, 0.0),
    9: (-3.438, -1.375e-01, 1.21e-01, -3.094e-02, 2.475e-02, -1.596e-02, 2.703e-03),
    10: (0.0, -1.172e-01, 3.168e-02, 5.896e-03, -3.653e-03, 5.494e-04, -2.701e-05),
    11: (-7.124, -1.095e-01, 4.7e-02, -1.609e-02, 3.512e-03, -4.539e-04, 2.607e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9195031B2/example-7")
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

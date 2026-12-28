"""US9042035B2/embodiment-8: miniature camera lens, 5 elements, 7.502 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.502 / 1.88
HALF_FIELD = 33.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.033, 1.47, (1.53113, 55.75)),  # 1
    (-20.091, 0.0, None),
    (INF, 0.47, None),  # 3: stop
    (-5.764, 0.6, (1.65055, 21.53)),
    (-600.0, 0.574, None),  # 5
    (3.949, 0.89, (1.53113, 55.75)),
    (10.172, 0.834, None),
    (-4.247, 1.28, (1.53113, 55.75)),
    (-1.791, 0.576, None),
    (-11755.0, 0.7, (1.53113, 55.75)),  # 10
    (1.927, 0.604, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.814e-03, -6.805e-04, 1.399e-04, -6.015e-05, 0.0),
    2: (0.0, -2.928e-03, -6.194e-04, -4.257e-04, 4.884e-05, 0.0),
    4: (0.0, 7.982e-03, -6.497e-04, -5.815e-04, 1.134e-04, 0.0),
    5: (0.0, -3.242e-03, 1.933e-03, -5.643e-04, 5.448e-05, 0.0),
    6: (0.0, -1.864e-02, 4.787e-04, -1.642e-04, -1.401e-05, 0.0),
    7: (0.0, 2.786e-04, -2.883e-03, 2.854e-04, -3.719e-05, 0.0),
    8: (0.0, 1.222e-02, -1.449e-03, -1.396e-04, -1.283e-06, 0.0),
    9: (-3.817, -1.194e-02, 3.362e-03, -7.116e-04, 4.989e-05, 0.0),
    10: (-0.000000005674, -2.367e-02, 2.369e-03, -3.634e-04, 2.046e-05, 0.0),
    11: (-6.846, -1.38e-02, 1.253e-03, -1.115e-04, 5.128e-06, -9.891e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9042035B2/embodiment-8")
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

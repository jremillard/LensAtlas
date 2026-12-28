"""US8917457B2/example-4: miniature camera lens, 5 elements, 4.089 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3  # not given in the patent
EPD = 4.089 / 2.41
HALF_FIELD = 35.804

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.95, 0.535, (1.5447, 56.15)),  # 1
    (-38.523, 0.0, None),
    (INF, 0.1, None),  # 3: stop
    (2.499, 0.23, (1.632, 23.41)),
    (1.392, 0.726, None),  # 5
    (2.405, 0.396, (1.5447, 56.15)),
    (2.468, 0.408, None),
    (-5.418, 0.645, (1.5447, 56.15)),
    (-1.76, 0.25, None),
    (1.536, 0.474, (1.53048, 55.72)),  # 10
    (0.919, 0.735, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.30243, -2.8002e-03, -2.9517e-02, 3.4971e-02, -3.3248e-02, 0.0, 0.0, 0.0),
    2: (-14.013, -5.523e-02, 1.4702e-01, -1.9517e-01, 7.1396e-02, 0.0, 0.0, 0.0),
    4: (-20.622, -2.7472e-02, 1.9885e-01, -2.376e-01, 1.0061e-01, -6.8691e-03, 0.0, 0.0),
    5: (-5.642, 5.8302e-02, 8.4456e-02, -5.0109e-02, -5.3197e-02, 4.9364e-02, 0.0, 0.0),
    6: (-6.2762, -3.1708e-02, 6.187e-03, -1.4411e-04, -5.3252e-04, -1.6564e-04, 0.0, 0.0),
    7: (-4.8687, -2.513e-02, -1.0666e-02, 1.0673e-02, -5.8414e-03, 9.5948e-04, 0.0, 0.0),
    8: (-200.0, -5.3315e-02, 3.8504e-02, -1.7963e-02, 4.1318e-03, -2.6521e-04, 0.0, 0.0),
    9: (-1.7424, -3.7902e-02, 3.6037e-02, -1.7731e-02, 1.0871e-02, -2.6589e-03, 1.478e-05, 4.5854e-05),
    10: (-10.849, -1.5806e-01, 6.4023e-02, -1.0627e-02, 3.6323e-04, 8.9482e-05, -7.2474e-06, 0.0),
    11: (-4.3003, -9.5804e-02, 3.6222e-02, -1.0191e-02, 1.8946e-03, -2.0474e-04, 9.4721e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917457B2/example-4")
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

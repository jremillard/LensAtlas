"""US8917455B2/embodiment-3: miniature camera lens, 6 elements, 4.156 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.156 / 3.2
HALF_FIELD = 38.568

ROWS = [  # radius, thickness, (index, Abbe number)
    (-51.6608, 0.55, (1.53071, 55.67)),  # 1
    (3.8768, 3.202, None),
    (4.5535, 0.7634, (1.63493, 23.89)),
    (8.1682, 3.82, None),
    (INF, 0.0, None),  # 5: stop
    (2.2847, 1.211, (1.53071, 55.67)),
    (-4.8589, 0.2, None),
    (27.5864, 0.5, (1.63493, 23.89)),
    (1.9602, 0.5251, None),
    (1.9235, 0.71, (1.53071, 55.67)),  # 10
    (1.9019, 0.909, None),
    (13.5849, 1.5632, (1.63493, 23.89)),
    (-23.9264, 1.2468, None),
    (INF, 0.4, (1.51633, 64.14)),
    (INF, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (5.0, -2.36892e-03, 2.28612e-04, -5.01395e-06),
    2: (-5.0, 6.35893e-03, -6.43852e-04, 6.13916e-05),
    3: (-4.992, 2.91448e-03, -7.05027e-04, 8.6567e-05),
    4: (-1.084, -3.57126e-03, -4.87021e-05, 6.46356e-05),
    6: (-1.312, 5.44552e-03, 3.11419e-03, -8.98067e-04),
    7: (-4.146, 2.83431e-02, -1.0009e-02, 6.33877e-04),
    8: (0.0, 2.55526e-02, -8.57471e-03, 0.0),
    9: (-3.832, 3.21058e-02, 7.16734e-03, 7.08642e-04),
    10: (-3.755, -1.67129e-02, -5.64958e-03, 3.2829e-03),
    11: (-1.122, -4.68131e-02, 2.86083e-03, 8.24444e-04),
    12: (0.756, -3.58875e-03, 7.72697e-04, -1.41169e-05),
    13: (-5.0, -5.333e-03, 7.14335e-04, 2.85829e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917455B2/embodiment-3")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

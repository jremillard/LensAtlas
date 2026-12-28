"""US9952406B2/table-1: miniature camera lens, 7 elements, 4.547 mm, f/2.355. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.547 / 2.355

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.95, 0.37, (1.544, 56.1)),  # 1: stop
    (2.711, 0.08, None),
    (2.478, 0.514, (1.544, 56.1)),
    (-7.494, 0.1, None),
    (-8.354, 0.24, (1.639, 23.2)),  # 5
    (4.731, 0.213, None),
    (4.292, 0.317, (1.639, 23.2)),
    (4.034, 0.121, None),
    (-35.733, 0.467, (1.544, 56.1)),
    (-3.222, 0.259, None),  # 10
    (-2.446, 0.352, (1.639, 23.2)),
    (-2.118, 0.401, None),
    (-9.809, 0.763, (1.534, 55.7)),
    (2.087, 0.154, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.6069, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.848, -2.4e-02, -2.1e-02, 6e-03, -2.2e-02, 9e-03),
    2: (0.0, -7.2e-02, -3.7e-02, 1.58e-01, -1.7e-01, 5.3e-02),
    3: (0.0, -2.7e-02, -2.4e-02, 1.83e-01, -1.52e-01, 4.1e-02),
    4: (-51.016, -1.8e-02, -8.3e-02, 2.06e-01, -1.47e-01, 3.6e-02),
    5: (-38.78, 3.5e-02, -9.7e-02, 2.22e-01, -1.98e-01, 6.4e-02),
    6: (17.336, -1.3e-02, 4.6e-02, -2.5e-02, 1.8e-02, -5e-03),
    7: (0.0, -1.8e-01, 1.51e-01, -1.63e-01, 1.31e-01, -4e-02),
    8: (-27.496, -1.43e-01, 1.3e-01, -1.19e-01, 7.7e-02, -1.7e-02),
    9: (0.0, -1.03e-01, 1.07e-01, -6.1e-02, 2.1e-02, -1e-03),
    10: (0.0, 0.0, 1.07e-01, -8.2e-02, 1.1e-02, -1e-03),
    11: (0.0, 1.23e-01, -1.36e-01, 5.7e-02, -2.2e-02, 4e-03),
    12: (-0.194, 1.21e-01, -9.9e-02, 3.8e-02, -1.1e-02, 2e-03),
    13: (-62.71, -1.36e-01, 2.4e-02, -2e-03, -2e-03, 0.0),
    14: (-10.695, -5.3e-02, 1.4e-02, -3e-03, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952406B2/table-1")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 14, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[13:-1])
print(json.dumps(out))

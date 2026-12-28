"""US9952406B2/table-7: miniature camera lens, 7 elements, 4.294 mm, f/2.295. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.294 / 2.295

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.957, 0.369, (1.544, 56.1)),  # 1: stop
    (3.273, 0.1, None),
    (2.922, 0.395, (1.544, 56.1)),
    (-9.89, 0.1, None),
    (-11.571, 0.24, (1.639, 23.2)),  # 5
    (4.736, 0.204, None),
    (3.225, 0.301, (1.544, 56.1)),
    (4.458, 0.292, None),
    (-6.636, 0.388, (1.544, 56.1)),
    (-2.827, 0.091, None),  # 10
    (-2.549, 0.402, (1.639, 23.2)),
    (-2.415, 0.255, None),
    (7.668, 0.824, (1.534, 55.7)),
    (1.542, 0.238, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.609, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.329, -2.8e-02, -2.9e-02, -5e-03, -2.4e-02, 1.4e-02),
    2: (0.0, -9.3e-02, -4.2e-02, 1.51e-01, -1.71e-01, 5.9e-02),
    3: (0.0, -3.5e-02, -1.3e-02, 1.96e-01, -1.5e-01, 2.8e-02),
    4: (-13.978, -1.7e-02, -9.7e-02, 2.31e-01, -1.6e-01, 3.2e-02),
    5: (-38.652, 2.4e-02, -1.1e-01, 2.06e-01, -1.76e-01, 6.6e-02),
    6: (18.037, -1.7e-02, 3.6e-02, -2e-02, 4e-03, 9e-03),
    7: (0.0, -1.47e-01, 9.9e-02, -6.8e-02, 5.4e-02, -2.3e-02),
    8: (-1.035, -1.18e-01, 5.5e-02, -4.1e-02, 4.6e-02, -1.5e-02),
    9: (5.877, -1.1e-01, 7.8e-02, -4.1e-02, 1.5e-02, 0.0),
    11: (0.0, 2.42e-01, -2.31e-01, 1.15e-01, -3.8e-02, 5e-03),
    13: (-6.71, -1.43e-01, 1.7e-02, 1e-03, -1e-03, 0.0),
    14: (-6.72, -5.6e-02, 1.4e-02, -3e-03, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952406B2/table-7")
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

"""US9952406B2/table-5: miniature camera lens, 7 elements, 4.386 mm, f/2.307. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.386 / 2.307

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.186, 0.368, (1.544, 56.1)),  # 1: stop
    (4.26, 0.1, None),
    (2.946, 0.423, (1.544, 56.1)),
    (-5.824, 0.1, None),
    (-6.306, 0.24, (1.639, 23.2)),  # 5
    (4.638, 0.3, None),
    (13.116, 0.318, (1.639, 23.2)),
    (-83.608, 0.102, None),
    (-4.616, 0.3, (1.544, 56.1)),
    (-4.751, 0.112, None),  # 10
    (-3.645, 0.537, (1.544, 56.1)),
    (-1.619, 0.691, None),
    (-5.209, 0.493, (1.534, 55.7)),
    (2.039, 0.166, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.614, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.133, -3.5e-02, -1.6e-02, -1e-02, 8e-03, -2e-03),
    2: (0.0, -9.2e-02, 3.9e-02, 2.6e-02, -2.1e-02, -1e-03),
    3: (0.0, -3.8e-02, 3.9e-02, 7e-02, -6.5e-02, 1.5e-02),
    4: (-8.0, -1e-03, -7.3e-02, 1.08e-01, -6.8e-02, 1.9e-02),
    5: (-38.78, 3.5e-02, -5.5e-02, 1.24e-01, -1.14e-01, 4e-02),
    6: (16.697, -4e-03, 2.9e-02, 2.3e-02, -9e-03, -8e-03),
    7: (0.0, -1.66e-01, 1.8e-02, -7e-03, 1.09e-01, -6e-02),
    8: (-9.207, -1.33e-01, 3e-02, -2e-02, 4.2e-02, -1.3e-02),
    9: (-1.83, -3.9e-02, 9.5e-02, -1.08e-01, 4.5e-02, -3e-03),
    10: (0.0, 1.2e-02, 3.2e-02, 3.5e-02, -1.4e-02, 0.0),
    11: (0.0, 7.4e-02, -8.9e-02, 7.3e-02, -2.8e-02, 2e-03),
    12: (-2.667, 5.5e-02, -3.7e-02, 3.2e-02, -1.4e-02, 2e-03),
    14: (-10.694, -4.9e-02, 1.2e-02, -2e-03, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952406B2/table-5")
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

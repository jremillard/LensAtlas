"""US9952406B2/table-3: miniature camera lens, 7 elements, 4.574 mm, f/2.355. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.574 / 2.355

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.95, 0.378, (1.544, 56.1)),  # 1: stop
    (3.284, 0.1, None),
    (2.921, 0.4, (1.544, 56.1)),
    (-8.375, 0.1, None),
    (-9.516, 0.22, (1.639, 23.2)),  # 5
    (4.647, 0.254, None),
    (4.611, 0.35, (1.639, 23.2)),
    (4.472, 0.141, None),
    (-38.36, 0.367, (1.544, 56.1)),
    (-3.349, 0.381, None),  # 10
    (-1.934, 0.311, (1.639, 23.2)),
    (-1.766, 0.272, None),
    (-13.212, 0.902, (1.534, 55.7)),
    (2.062, 0.176, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.605, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.02, -2.7e-02, -2.5e-02, 2e-03, -1.6e-02, 9e-03),
    2: (0.0, -8.1e-02, -3.5e-02, 1.58e-01, -1.61e-01, 5.1e-02),
    3: (0.0, -2.6e-02, -2.3e-02, 2.03e-01, -1.66e-01, 3.7e-02),
    4: (-30.147, 4e-03, -1.14e-01, 2.46e-01, -1.95e-01, 5.4e-02),
    5: (-38.78, 3.6e-02, -1e-01, 2.29e-01, -2.08e-01, 7.7e-02),
    6: (17.506, -2.4e-02, 1.07e-01, -1.3e-02, 1.6e-02, -4e-03),
    7: (0.0, -1.52e-01, 1.14e-01, -1.22e-01, -1.07e-01, -3.8e-02),
    8: (-24.728, -1.24e-01, 1.05e-01, -1.07e-01, 7.9e-02, -1.9e-02),
    9: (0.0, -8.1e-02, 7.4e-02, -6.4e-02, 3.5e-02, -5e-03),
    10: (0.0, -1.07e-01, -1.66e-01, -1.07e-01, 2.29e-01, 0.0),
    11: (0.0, 1.4e-01, -1.42e-01, 5.3e-02, -1.5e-02, 1e-03),
    12: (-0.226, 1.39e-01, -1.12e-01, 4.3e-02, -1.1e-02, 1e-03),
    13: (-62.71, -1.2e-01, 1.7e-02, -1e-03, -1e-03, 0.0),
    14: (-10.695, -4.2e-02, 1e-02, -2e-03, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952406B2/table-3")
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

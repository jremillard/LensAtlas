"""US7821725B2/example-1: camera lens, 4 elements, 2.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 2.9 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.932, 0.25, (1.513, 55)),  # 1
    (INF, 0.3, (1.47, 65)),  # 2: stop
    (INF, 0.11, (1.572, 35)),
    (1.813, 0.95, None),
    (2.19, 0.19, (1.572, 35)),  # 5
    (INF, 0.3, (1.47, 65)),
    (INF, 0.23, (1.572, 35)),
    (1.732, 0.2, None),
    (INF, 0.5, (1.5163, 64)),
    (INF, 0.23, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.096957, 4.1805e-02, -8.9339e-02, 5.2932e-01, 0.0, 0.0, 0.0, 0.0),
    4: (8.553, 1.3231e-01, -1.1205e+00, 7.7847e+00, -1.6966e+01, 0.0, 0.0, 0.0),
    5: (-43.973, 1.4086e-01, -6.5644e-01, 8.5453e-01, -5.742e-01, 1.5055e-01, 1.0404e-03, -8.2412e-04),
    8: (-13.068, 2.8672e-02, -1.4556e-01, 6.8155e-02, -4.1885e-03, -9.3538e-03, 2.6924e-03, -1.094e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7821725B2/example-1")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

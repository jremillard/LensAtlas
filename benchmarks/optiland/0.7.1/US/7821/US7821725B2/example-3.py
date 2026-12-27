"""US7821725B2/example-3: camera lens, 4 elements, 2.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 2.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.919, 0.27, (1.54, 41)),  # 1
    (INF, 0.32, (1.47, 65)),  # 2: stop
    (INF, 0.05, (1.58, 29)),
    (1.549, 0.84, None),
    (3.274, 0.08, (1.58, 29)),  # 5
    (INF, 0.37, (1.47, 65)),
    (INF, 0.29, (1.58, 29)),
    (2.952, 0.2, None),
    (INF, 0.5, (1.5163, 64)),
    (INF, 0.36, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.32759, -7.2183e-02, 1.5957e+00, -1.5717e+01, 7.4514e+01, -1.8079e+02, 1.8174e+02),
    4: (5.3153, 3.1496e-02, 7.4374e-01, 1.9502e-01, -3.4868e+01, 1.9812e+02, -3.3836e+02),
    5: (-30.0, -3.7043e-02, -4.8338e-01, 9.9285e-01, -9.8344e-01, 4.0932e-01, -3.8158e-02),
    8: (-1.6307, -6.0525e-02, -1.2847e-01, 8.9333e-02, -1.0019e-02, -1.278e-02, 3.604e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7821725B2/example-3")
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

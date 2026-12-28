"""US10649184B2/embodiment-6: wide-angle lens, 8 elements, 2 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 2 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.507, 1.25, (1.48749, 70.2)),  # 1
    (10.511, 3.06, None),
    (15.428, 1.0, (1.95906, 17.5)),
    (7.299, 5.53, None),
    (-30.857, 1.0, (1.72903, 54)),  # 5
    (3.923, 1.59, None),
    (9.089, 13.77, (2.00069, 25.5)),
    (-30.3, 1.45, None),
    (INF, 1.1, None),  # 9: stop
    (6.33, 5.69, (1.497, 81.5)),  # 10
    (-6.332, 0.41, None),
    (-4.591, 0.4, (1.85478, 24.8)),
    (37.865, 2.66, (1.497, 81.5)),
    (-6.205, 0.3, None),
    (10.007, 3.12, (1.55332, 71.7)),  # 15
    (-7.135, 1.46, None),
    (INF, 1.6, (1.5163, 64.1)),
    (INF, 2.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (3.99706, 0.0, 7.54242e-07, -4.06321e-07, 9.99311e-09),
    6: (-3.19199, 2.82797e-03, -9.139e-05, -4.23232e-07, 7.13283e-08),
    15: (1.04119, -1.28724e-03, 5.41024e-05, -3.15358e-06, 4.81716e-08),
    16: (0.0522651, 1.16275e-03, -1.42289e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10649184B2/embodiment-6")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))

"""Phone camera lens of two aspheric plastic lenses with the stop in front, 2.003 mm, f/2.88, example 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-99.999, -0.0964915, -1.52435, 11.0733, -47.9801, 0.0, 0.0),
    3: (-0.373112, 0.372983, -0.0321133, -0.34984, 0.493414, 0.0, 0.0),
    4: (-1.0206, 0.780649, 1.46099, -7.25744, 11.1634, -6.78674, 0.0),
    5: (-1.06921, 0.166446, 0.25103, 0.188264, -0.949449, 0.914656, -0.297099),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2, None),  # 1
    (4.327, 1.1, 1.53175),
    (-0.657, 0.38, None),
    (-0.351, 0.6, 1.583),
    (-0.599, 0.1, None),  # 5
    (INF, 0.3, 1.51633),
    (INF, 0.15, None),
    (INF, 0.4, 1.51633),
    (INF, 0.54, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813100B2/example-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

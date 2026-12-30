"""Phone camera lens of two aspheric plastic lenses with the stop in front, 3.33 mm, f/2.88, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (13.906, -0.042652, -0.18743, 0.42613, -0.72327, 0.006984),
    3: (-0.15797, 0.01733, -0.010029, -0.011075, 0.014068, -0.0033512),
    4: (-1.1454, -0.12942, 0.049864, 0.035928, 0.0078128, -0.013071),
    5: (-1.1391, -0.006949, 0.012279, 0.005304, 0.001449, -0.00080376),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2, None),  # 1
    (5.371, 1.79, 1.5304),
    (-1.233, 0.69, None),
    (-0.597, 0.82, 1.583),
    (-0.945, 1.946, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813100B2/example-2")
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

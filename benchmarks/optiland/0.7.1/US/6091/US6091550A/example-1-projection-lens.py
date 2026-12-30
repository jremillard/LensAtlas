"""Wide-angle projection lens for reflective liquid crystal panels, F/2.7, screen at 845 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 845.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.0812, -5.62196e-06, 1.09438e-08, -1.32364e-10, 2.89984e-13, -6.73542e-17, -8.2521e-19),
    14: (0.0, -5.43102e-06, 2.217e-10, -5.54474e-13, -1.24165e-16, 2.82502e-19, 7.35801e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.0087, 3.32, 1.493),  # 1
    (21.0644, 13.69, None),
    (-161.7495, 2.0, 1.83408),
    (34.7412, 32.3, None),
    (INF, 4.0, None),  # 5
    (99.8363, 7.42, 1.75275),
    (-98.174, 34.82, None),
    (60.073, 20.0, 1.51996),
    (-46.7347, 1.47, None),
    (-44.14, 8.0, 1.84349),  # 10
    (169.1924, 1.03, None),
    (79.6914, 10.0, 1.52661),
    (-104.8306, 14.34, None),
    (214.0223, 13.1, 1.493),
    (-60.5367, 11.3, None),  # 15
    (INF, 41.23, 1.5168),
    (INF, 6.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6091550A/example-1-projection-lens")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))

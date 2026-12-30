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
    2: (-0.1173, -8.62873e-06, 3.19882e-08, -1.67085e-10, 2.48803e-13, -6.12963e-18, -4.44236e-19),
    14: (0.0, -4.38734e-06, 1.05685e-09, -8.03644e-13, -7.75876e-16, 7.21641e-20, 1.05743e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (28.531, 5.0, 1.493),  # 1
    (22.3378, 18.65, None),
    (-92.2092, 2.0, 1.85),
    (28.2673, 32.25, None),
    (INF, 4.0, None),  # 5
    (101.4209, 7.42, 1.78413),
    (-78.8575, 33.19, None),
    (58.2656, 17.79, 1.4875),
    (-46.7277, 1.41, None),
    (-42.3044, 2.0, 1.84699),  # 10
    (139.4807, 0.01, None),
    (86.9467, 8.31, 1.4875),
    (-88.0848, 25.85, None),
    (75.8363, 14.56, 1.493),
    (-88.1819, 10.35, None),  # 15
    (INF, 41.23, 1.5168),
    (INF, 6.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6091550A/example-2-projection-lens")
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

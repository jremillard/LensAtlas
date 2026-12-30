"""Wide-angle projection lens for reflective liquid crystal panels, screen at 845 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 845.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.21996e-06, -7.8862e-09, 4.52734e-12, 2.81555e-15, -1.80179e-17),
    16: (0.0, -2.39194e-06, -5.23377e-10, -5.3322e-13, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (53.65689, 10.0, 1.834387),  # 1
    (28.68577, 9.940042, None),
    (214.83798, 2.8, 1.710031),
    (32.58226, 24.06043, None),
    (76.90179, 6.75111, 1.85),  # 5
    (-147.6845, 0.1, None),
    (INF, 30.336, 1.5168),
    (INF, 0.0, None),
    (INF, 31.638659, None),
    (171.65358, 12.054459, 1.627529),  # 10
    (-39.68992, 1.3528, None),
    (-35.01697, 2.8, 1.764543),
    (-1962.54668, 0.744422, None),
    (108.9945, 14.011345, 1.708361),
    (-62.87504, 2.416859, None),  # 15
    (84.33803, 5.145542, 1.4914),
    (746.3326, 8.959087, None),
    (INF, 41.225245, 1.5168),
    (INF, 5.999997, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6315415B1/example-3")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))

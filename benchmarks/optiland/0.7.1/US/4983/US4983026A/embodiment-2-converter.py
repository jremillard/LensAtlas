"""Camera lens, 7 elements, 58.5 mm, f/4.3. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 5.8312e-05, -1.8505e-06, 9.7888e-08, -1.3316e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.91, 4.1, 1.7725),  # 1
    (39.93, 1.0, None),
    (-77.92, 2.02, 1.584),
    (12.05, 2.29, None),
    (-29.34, 2.23, 1.4914),  # 5
    (-15.76, 0.33, None),
    (14.57, 2.21, 1.4914),
    (29.1, 2.0, None),
    (INF, 1.4, None),
    (500.0, 1.87, 1.4914),  # 10
    (-16.0, 1.27, None),
    (-15.03, 1.04, 1.7883),
    (7.71, 3.0, 1.805),
    (5194.1, 30.203, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4983026A/embodiment-2-converter")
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
out["ratio"] = None  # this program cannot calculate it
print(json.dumps(out))

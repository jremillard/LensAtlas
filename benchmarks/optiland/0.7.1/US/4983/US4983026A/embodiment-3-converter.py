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
    8: (0.0, 3.3431e-05, 1.0377e-06, -5.3948e-08, 1.0882e-09),
    10: (0.0, 6.0595e-05, 5.3672e-09, 1.8969e-08, 4.9203e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.23, 4.12, 1.78831),  # 1
    (35.36, 1.25, None),
    (-51.07, 2.1, 1.584),
    (15.22, 2.14, None),
    (-29.3, 2.34, 1.4914),  # 5
    (-14.98, 0.33, None),
    (14.62, 2.22, 1.4914),
    (31.78, 2.0, None),
    (INF, 1.4, None),
    (-100.0, 1.72, 1.584),  # 10
    (-22.0, 2.54, None),
    (-11.35, 0.8, 1.805),
    (-89.79, 0.17, None),
    (-132.01, 2.52, 1.54072),
    (-20.17, 32.429, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4983026A/embodiment-3-converter")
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

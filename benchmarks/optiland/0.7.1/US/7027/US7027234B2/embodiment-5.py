"""Camera lens, 3 elements, 2.6 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2  # not given in the patent
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1398380000.0, -0.184276, -0.146215, -0.861596, 1.55364),
    4: (-0.617306, -0.0165508, -0.0814816, 0.169563, -0.0993681),
    5: (-0.80306, 0.369603, 1.66349, -1.83815, 0.891812),
    6: (-0.962718, 0.0532252, 0.503029, -0.25474, 0.0209739),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.16, None),  # 1
    (INF, 0.16, None),
    (-5288.01, 1.07, 1.583),
    (-0.95, 0.493862, None),
    (-0.468, 0.42, 1.607),  # 5
    (-0.697, 0.421569, None),
    (INF, 0.55, 1.517),
    (INF, 1.233452, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7027234B2/embodiment-5")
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

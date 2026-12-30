"""Camera lens, 4 elements, 35 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 9.2446e-05, 3.7307e-06, -7.5406e-08, 4.7145e-10),
    8: (-0.0125, 0.00069862, -1.2745e-07, 8.4542e-07, -1.9435e-08),
    9: (0.3297, 0.00067651, -2.254e-06, 8.0052e-07, -1.1065e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.108, 5.3, 1.7725),  # 1
    (13.538, 1.7, None),
    (-23.985, 1.0, 1.76182),
    (12.574, 0.5, None),
    (13.053, 2.6, 1.834),  # 5
    (-18.981, 1.0, None),
    (INF, 1.0, None),
    (-13.342, 1.0, 1.49241),
    (-15.814, 26.1, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5546236A/embodiment-5")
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

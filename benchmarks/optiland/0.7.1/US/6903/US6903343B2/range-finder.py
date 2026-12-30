"""US6903343B2: Folded telescope of a laser range finder, 110 mm, F/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 1.57  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.71138, 7.81079515e-09, -8.67331508e-12, 7.68734099e-15, -2.08584022e-18),
    3: (0.0, 3.08940027e-07, 4.75218291e-10, -2.88647494e-12, 6.84051841e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 76.2, None),  # 1
    (-236.797214, -68.58, "mirror"),
    (-414.972972, 43.18, "mirror"),
    (88.9, -40.64, "mirror"),
    (INF, 42.60342, "mirror"),  # 5
    (17.8988555, 2.54, 3.476107),
    (20.3283619, 10.22858, None),
    (INF, -19.05, "mirror"),
    (INF, 57.16016, "mirror"),
    (12.5359952, 2.54, 3.476107),  # 10
    (18.5596756, 8.85037143, None),
    (INF, 0.508, 1.745889),
    (INF, 1.016, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6903343B2/range-finder")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["image"] = focus(lens)
print(json.dumps(out))

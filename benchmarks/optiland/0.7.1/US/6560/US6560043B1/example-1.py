"""Camera module lens, 3 elements, 4.506 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-17.96771, -0.05398394, 0.009428768, -0.000591703),
    5: (-2.93599, -0.1027686, -0.01128442, 0.0),
    7: (0.0, 0.003532775, -0.0005881568, 0.0),
    8: (-1.753994, -0.02192258, 0.0003061948, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.25, None),  # 1
    (-3.936, 1.5, 1.52),
    (-1.954, 0.23, None),
    (INF, 1.2, None),
    (-1.635, 0.8, 1.62),  # 5
    (-42.103, 0.08, None),
    (13.973, 2.04, 1.52),
    (-1.742, 5.1608, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6560043B1/example-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_element1"] = focal_length(build(ROWS[1:3], first=2))
out["f_element2"] = focal_length(build(ROWS[4:6], first=5))
out["f_element3"] = focal_length(build(ROWS[6:8], first=7))
print(json.dumps(out))

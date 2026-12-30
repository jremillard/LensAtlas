"""Camera lens, 3 elements, 2.681 mm, f/2.8. Optiland 0.7.1.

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
    3: (0.0, -0.249247, 0.283331, -2.25748, 3.07337),
    4: (-0.756301, 0.0385687, -0.0790055, 0.11148, -0.0825811),
    5: (-0.869146, 0.388165, 0.599971, -0.421568, 0.100493),
    6: (-0.704793, 0.0902893, 0.22594, -0.0559497, 0.0151387),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.161538, None),  # 1
    (INF, 0.168242, None),
    (-7.376, 1.03, 1.525),
    (-0.847, 0.553259, None),
    (-0.478, 0.6, 1.584),  # 5
    (-0.724, 0.846112, None),
    (INF, 0.55, 1.517),
    (INF, 1.07109, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7027234B2/embodiment-7")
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

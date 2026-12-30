"""Lens of a camera for three colors with prism, 8 elements, 7.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.36  # no value depends on it

POSITIONS = {  # d15, d18
    1: (0.7904, 0.0045),
    2: (0.5983, 0.1918),
    3: (0.0, 0.796),
}

ASPHERES = {  # surface: K, A2, A4, A6
    3: (154.566, 0.0081, 3.0566e-05, -2.2647e-08),
    13: (-0.8011, 0.0005, 1.4155e-05, -1.0778e-08),
}  # fmt: skip


def rows(d15, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (72.89114, 3.0, 1.5725),  # 1
        (19.09028, 5.019351, None),
        (170.0669, 1.99998, 1.6229),
        (16.06152, 27.8568, None),
        (-60.58913, 2.4, 1.6516),  # 5
        (20.62192, 5.8, 1.7552),
        (-55.68347, 25.75514, None),
        (INF, 2.736807, None),
        (187.0437, 5.2, 1.523),
        (-10.67661, 2.2, 1.805),  # 10
        (-38.63693, 7.863017, None),
        (139.4467, 7.805505, 1.6229),
        (-16.9678, 1.5, None),
        (INF, 35.335, 1.6034),
        (INF, d15, None),  # 15
        (INF, 1.5, 1.7847),
        (-78.69214, 5.235, None),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6215597B1/table-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["bf_3"] = focus(lens)
print(json.dumps(out))

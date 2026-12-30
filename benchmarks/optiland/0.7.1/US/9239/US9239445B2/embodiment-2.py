"""Miniature camera lens, 3 elements, 1.007 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.7561355, -4.7483345, 28.70249, -87.058066, 156.3113, 0.0),
    2: (-2.691988, 4.9768916, 12.253923, -565.16492, 11422.626, -55088.931, 0.0),
    4: (79.55649, 0.49135067, -29.609457, 270.28075, 386.65537, -16810.02, 93089.076),
    5: (-0.8902057, 5.27478, -47.780443, 219.54188, -223.85741, -2232.5315, 7820.2745),
    6: (-235.3527, -1.0821187, -12.599217, 60.170011, -99.428194, 87.242637, 118.88525),
    7: (-7.103345, -1.6647726, 3.3803867, -5.9186668, 14.089898, -29.840437, 38.83636),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.762649, 0.3081297, 1.5441),  # 1
    (1.230835, 0.1580928, None),
    (INF, 0.1637645, None),
    (3.906848, 0.6088281, 1.5441),
    (-0.2984624, 0.02, None),  # 5
    (2.704055, 0.2220229, 1.635505),
    (0.4256271, 0.1321043, None),
    (INF, 0.21, 1.5168),
    (INF, 0.4787061, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9239445B2/embodiment-2")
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
# From surface 7, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[6:-1])
print(json.dumps(out))

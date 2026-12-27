"""US9116335B2/example-5: zoom lens, 8 elements, 5.15 to 39.85 mm, f/3.07 to 7.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d9, d14, d16
    1: (5.15, 3.07, 0.35, 12.33, 5.55, 2.88),
    2: (12.2, 3.77, 4.73, 5.17, 7.2, 4.96),
    3: (39.85, 7.05, 7.67, 0.4, 25.64, 2.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.0331479, -1.01862e-04, 1.20706e-05, -7.9862e-07, 0.0, 0.0),
    9: (4.32897, 6.11365e-05, 1.21353e-05, -1.40008e-07, -4.54412e-08, 1.35595e-09),
    10: (-1.3306, 1.36298e-03, -9.758e-06, -1.11354e-05, 0.0, 0.0),
    13: (-0.00667609, -7.05452e-04, 2.25273e-04, 1.08719e-05, 6.84642e-06, -9.44432e-07),
    14: (-0.29801, 1.93189e-03, 3.72628e-04, 4.77425e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (13.359, 0.5, (1.92286, 18.9)),  # 1
        (10.149, 2.68, (1.788, 47.4)),
        (59.994, d3, None),
        (53.592, 0.3, (1.7725, 49.6)),
        (4.719, 2.42, None),  # 5
        (-11.137, 0.3, (1.7725, 49.6)),
        (19.262, 0.05, None),
        (9.131, 1.26, (1.6355, 23.9)),
        (-32.311, d9, None),
        (4.091, 1.36, (1.6935, 53.2)),  # 10
        (-21.689, 0.18, None),
        (INF, 0.14, None),  # 12: stop
        (12.147, 0.31, (1.6355, 23.9)),
        (3.497, d14, None),
        (12.888, 1.58, (1.60311, 60.6)),  # 15
        (-2000.0, d16, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 2.02, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9116335B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 16, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[15:-1])
    )
print(json.dumps(out))

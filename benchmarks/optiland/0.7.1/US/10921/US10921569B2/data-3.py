"""US10921569B2/data-3: zoom lens, 13 elements, 9.06 to 35 mm, f/1.65 to 2.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d11, d17, d19, d21, d25
    1: (9.06, 1.65, 0.4, 12.8, 7.86, 4.63, 4.3, 4.66),
    2: (17.81, 2.3, 6.43, 5.07, 5.41, 6.68, 6.11, 9.48),
    3: (35.0, 2.68, 13.85, 0.6, 5.54, 7.06, 12.22, 12.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -3.4841e-07, 4.26662e-09, -8.01526e-12),
    5: (0.0, -1.27466e-05, -2.09736e-07, -2.72685e-09),
    13: (0.0, -3.00819e-05, -1.35667e-07, 2.21571e-09),
    14: (0.0, 3.77114e-05, -2.02472e-07, 2.36473e-09),
    21: (0.0, 1.4799e-05, 1.90732e-07, -3.40402e-10),
    24: (0.0, -5.1265e-05, 1.93088e-07, -9.34658e-10),
}  # fmt: skip


def rows(d3, d11, d17, d19, d21, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (31.192, 0.7, (1.98738, 16.4)),  # 1
        (22.438, 4.4, (1.80139, 45.5)),
        (357.283, d3, None),
        (45.306, 0.6, (1.85135, 40.1)),
        (8.785, 4.45, None),  # 5
        (-19.311, 0.45, (1.83481, 42.7)),
        (63.061, 0.05, None),
        (27.583, 1.9, (2.00272, 19.3)),
        (-32.364, 0.85, None),
        (-13.705, 0.4, (1.804, 46.6)),  # 10
        (-55.531, d11, None),
        (INF, 0.25, None),  # 12: stop
        (17.673, 3.1, (1.76802, 49.2)),
        (-35.987, 0.05, None),
        (16.538, 2.45, (1.7725, 49.6)),  # 15
        (-267.485, 0.5, (1.85478, 24.8)),
        (11.747, d17, None),
        (28.26, 2.0, (1.59282, 68.6)),
        (-62.418, d19, None),
        (241.562, 1.6, (1.59201, 67)),  # 20
        (-39.107, d21, None),
        (-60.711, 0.55, (1.89286, 20.4)),
        (61.094, 0.05, None),
        (15.973, 2.2, (1.76802, 49.2)),
        (42.476, d25, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.88, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10921569B2/data-3")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
print(json.dumps(out))

"""US7911708B2/example-1: zoom lens, 10 elements, 5.2 to 29.75 mm, f/3 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d20
    1: (5.2, 3.0, 0.78498, 7.9593, 3.07965, 2.91543),
    2: (15.0, 4.4, 12.19483, 2.23455, 1.73668, 9.94349),
    3: (29.75, 5.7, 20.65553, 0.85391, 8.77541, 9.98482),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (11.8959, 2.1841e-04, -2.6974e-06, 0.0, 0.0),
    9: (-100.0, 9.2051e-04, 4.7734e-05, -4.8305e-06, 2.3506e-07),
    11: (-0.4635, 1.747e-04, 2.2992e-05, 0.0, 0.0),
    15: (-100.0, 5.556e-04, 1.6461e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d18, d20):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (21.3725, 0.8, (1.90366, 31.31)),  # 1
        (15.773, 3.4, (1.603, 65.47)),
        (159.6044, d3, None),
        (20.6225, 0.7, (1.85135, 40.1)),
        (4.8, 3.0, None),  # 5
        (-6.8565, 0.6, (1.755, 52.29)),
        (17.0023, 0.3, None),
        (7.349, 1.4, (1.82114, 24.06)),
        (154.8042, d9, None),
        (INF, 0.3, None),  # 10: stop
        (4.6153, 1.5, (1.76802, 49.23)),
        (11.0713, 0.1, None),
        (7.2985, 0.8, (1.90366, 31.31)),
        (2.8, 2.9, (1.59201, 67.05)),
        (-20.7158, 0.3, None),  # 15
        (INF, 0.7, None),
        (17.5815, 0.6, (1.883, 40.77)),
        (8.7426, d18, None),
        (11.0019, 1.1, (1.5168, 64.12)),
        (24.7103, d20, None),  # 20
        (INF, 0.8, (1.5168, 64.12)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.12)),
        (INF, 0.406039, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7911708B2/example-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

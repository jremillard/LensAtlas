"""US9453992B2/example-6: zoom lens, 17 elements, 3.7 to 315 mm, f/3.3 to 7.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d15, d16, d26, d29
    1: (3.7, 3.3, 0.75, 32.79, 12.41, 5.78, 7.23),
    2: (36.65, 5.49, 44.52, 6.2, 2.04, 11.87, 30.4),
    3: (315.0, 7.5, 70.01, 1.09, 0.32, 40.31, 5.98),
}

ASPHERES = {  # surface: K, A4, A6
    17: (-3.88321, 2.42441e-04, -2.97008e-06),
    18: (0.0, 6.64524e-05, -1.47813e-06),
}  # fmt: skip


def rows(d7, d15, d16, d26, d29):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (124.862, 1.45, (1.883, 40.8)),  # 1
        (51.095, 5.4, (1.497, 81.5)),
        (870.523, 0.05, None),
        (54.702, 5.0, (1.456, 90.3)),
        (752.199, 0.05, None),  # 5
        (73.662, 2.7, (1.59282, 68.6)),
        (191.888, d7, None),
        (282.966, 0.75, (1.883, 40.8)),
        (8.03, 3.78, None),
        (74.646, 0.6, (1.804, 46.6)),  # 10
        (20.244, 1.78, None),
        (-33.432, 0.6, (1.91082, 35.3)),
        (55.047, 0.1, None),
        (20.037, 2.0, (1.95906, 17.5)),
        (-165.507, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (11.583, 2.6, (1.55332, 71.7)),
        (-4502.227, 1.99, None),
        (15.088, 0.6, (1.804, 46.6)),
        (10.931, 0.34, None),  # 20
        (17.086, 0.6, (2.0033, 28.3)),
        (10.789, 2.3, (1.497, 81.5)),
        (-16.03, 2.68, None),
        (249.758, 0.5, (1.7859, 44.2)),
        (11.0, 0.95, (1.69895, 30.1)),  # 25
        (20.015, d26, None),
        (22.084, 2.7, (1.51823, 58.9)),
        (-17.862, 0.5, (2.00069, 25.5)),
        (-28.637, d29, None),
        (50.0, 1.5, (1.51633, 64.1)),  # 30
        (INF, 0.48, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9453992B2/example-6")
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
    # From surface 31, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
print(json.dumps(out))

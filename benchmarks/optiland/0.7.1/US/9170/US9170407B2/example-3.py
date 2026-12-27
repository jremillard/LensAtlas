"""US9170407B2/example-3: zoom lens, 9 elements, 4.62 to 64 mm, f/3.62 to 7.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d16, d18
    1: (4.62, 3.62, 0.3, 15.5, 3.22, 3.41),
    2: (35.34, 5.58, 14.17, 2.25, 7.28, 8.24),
    3: (64.0, 7.19, 16.21, 0.55, 17.41, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (26.5834, 1.71375e-05, -4.5169e-08, 1.39286e-10),
    4: (-124.84, 1.97084e-04, -3.3791e-06, 1.45681e-08),
    5: (-0.457096, 1.19908e-03, 6.67977e-07, 9.73749e-07),
    11: (-1.06976, 1.39183e-04, 2.87949e-06, 0.0),
    12: (-4.40633, 3.44933e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (15.217, 0.65, (1.90366, 31.3)),  # 1
        (11.388, 4.61, (1.55332, 71.7)),
        (-117.884, d3, None),
        (-27.555, 0.5, (1.88202, 37.2)),
        (6.229, 2.28, None),  # 5
        (367.642, 0.3, (1.7725, 49.6)),
        (13.07, 0.05, None),
        (8.142, 1.19, (2.10205, 16.8)),
        (15.215, d9, None),
        (INF, -0.2, None),  # 10: stop
        (4.758, 1.45, (1.59201, 67)),
        (-13.876, 0.1, None),
        (4.006, 1.15, (1.58144, 40.8)),
        (29.994, 0.3, (2.001, 29.1)),
        (3.165, 1.34, None),  # 15
        (INF, d16, None),
        (11.483, 1.69, (1.60311, 60.6)),
        (206.466, d18, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.04, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9170407B2/example-3")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
print(json.dumps(out))

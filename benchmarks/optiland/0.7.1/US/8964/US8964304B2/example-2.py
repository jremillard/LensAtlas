"""US8964304B2/example-2: zoom lens, 7 elements, 4.87 to 48.5 mm, f/3.55 to 5.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d7, d12, d14
    1: (4.87, 3.55, 1.33, 20.02, 6.14, 3.22),
    2: (7.34, 3.87, 3.01, 11.9, 5.47, 5.64),
    3: (22.2, 5.02, 16.23, 3.32, 7.32, 9.71),
    4: (48.5, 5.79, 25.34, 0.95, 14.98, 5.78),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    4: (0.0, 0.0, 0.0, 0.0, 6.26238e-08, 0.0, -1.22122e-08, 0.0, 1.7906e-10, 0.0, 0.0),
    5: (-0.501501, -2.42927e-04, 1.35924e-04, -1.15312e-04, 1.4913e-05, 0.0, 1.00441e-07, 0.0, -2.64612e-08, 0.0, 4.87087e-10),
    8: (-0.814626, 0.0, -3.88658e-04, 0.0, -2.01115e-05, 0.0, 2.06505e-06, 0.0, -1.2285e-06, 0.0, 0.0),
    9: (0.0, 0.0, -7.58286e-05, 0.0, 1.5686e-05, 0.0, -1.2084e-05, 0.0, 0.0, 0.0, 0.0),
    13: (-5.86588, -2.02877e-04, -2.92829e-05, 0.0, 5.70356e-07, 0.0, -5.02333e-08, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.0, -3.17846e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (30.563, 3.31, (1.7725, 49.6)),  # 1
        (-46.732, 0.7, (2.00069, 25.5)),
        (-693.658, d3, None),
        (-47.006, 1.2, (1.85135, 40.1)),
        (5.122, 1.7, None),  # 5
        (8.701, 1.87, (2.14352, 17.8)),
        (14.029, d7, None),
        (5.53, 1.89, (1.58313, 59.4)),
        (-16.775, 0.85, None),
        (6.26, 0.85, (2.10205, 16.8)),  # 10
        (3.998, 0.6, None),
        (INF, d12, None),  # 12: stop
        (14.9, 1.4, (1.6935, 53.2)),
        (-451.928, d14, None),
        (INF, 0.8, (1.51633, 64.1)),  # 15
        (INF, 0.51, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8964304B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
print(json.dumps(out))

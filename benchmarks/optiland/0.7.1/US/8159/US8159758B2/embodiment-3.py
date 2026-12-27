"""US8159758B2/embodiment-3: zoom lens, 9 elements, 5.13 to 49.19 mm, f/2.79 to 6.08. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17
    1: (5.13, 2.79, 0.4, 18.23, 5.81, 2.47),
    2: (20.25, 4.34, 12.91, 2.37, 3.74, 11.81),
    3: (49.19, 6.08, 27.01, 1.17, 21.81, 4.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-46.2874, 1.76212e-05, 1.92866e-06, 3.85142e-09, 0.0),
    8: (-1.23639, -1.90246e-04, 4.39423e-06, -2.05897e-08, -6.2135e-10),
    11: (-1.58151, -2.8959e-05, -5.61142e-06, 0.0, 0.0),
    12: (-16.0851, -3.76595e-04, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (23.862, 0.9, (1.84666, 23.9)),  # 1
        (19.232, 3.1, (1.59282, 68.6)),
        (106.625, d3, None),
        (75.801, 0.7, (1.883, 40.8)),
        (7.289, 2.84, None),  # 5
        (-18.934, 0.55, (1.76753, 49.3)),
        (27.562, 0.23, None),
        (12.089, 1.4, (2.00178, 19.3)),
        (49.934, d9, None),
        (INF, -0.35, None),  # 10: stop
        (7.83, 2.1, (1.59201, 67)),
        (-16.38, 0.2, None),
        (4.207, 1.4, (1.60311, 60.6)),
        (7.573, 0.5, (2.00069, 25.5)),
        (3.471, d15, None),  # 15
        (15.4, 1.75, (1.6968, 55.5)),
        (79.588, d17, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 1.34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8159758B2/embodiment-3")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
print(json.dumps(out))

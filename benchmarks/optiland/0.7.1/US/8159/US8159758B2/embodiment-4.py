"""US8159758B2/embodiment-4: zoom lens, 9 elements, 5.13 to 39.5 mm, f/3.41 to 7.05. Optiland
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
    1: (5.13, 3.41, 0.48, 18.09, 5.44, 3.77),
    2: (18.02, 4.77, 10.07, 3.28, 6.18, 9.27),
    3: (39.5, 7.05, 15.95, 1.15, 20.96, 4.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-7.49412, -1.81694e-05, -3.69008e-06, 1.08496e-07, -4.71719e-09),
    11: (-1.48671, 5.14868e-05, -7.59365e-06, 0.0, 0.0),
    12: (8.75388, 4.36212e-04, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (17.962, 0.9, (1.84666, 23.9)),  # 1
        (15.006, 2.7, (1.59201, 67)),
        (93.07, d3, None),
        (-517.785, 0.7, (1.883, 40.8)),
        (6.397, 2.72, None),  # 5
        (-142.266, 0.55, (1.76753, 49.3)),
        (25.79, 0.3, None),
        (13.077, 1.3, (1.94595, 18)),
        (40.611, d9, None),
        (INF, -0.3, None),  # 10: stop
        (7.83, 1.6, (1.55332, 71.7)),
        (-16.38, 0.2, None),
        (3.789, 1.3, (1.60311, 60.6)),
        (6.413, 0.5, (2.00069, 25.5)),
        (3.19, d15, None),  # 15
        (14.551, 1.7, (1.6968, 55.5)),
        (127.295, d17, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8159758B2/embodiment-4")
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

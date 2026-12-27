"""US9057869B2/example-4: zoom lens, 14 elements, 4 to 174.61 mm, f/2.89 to 7.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d14, d20, d22, d27
    1: (4.0, 2.89, 0.77, 29.19, 13.49, 2.0, 2.0, 6.78),
    2: (12.42, 4.93, 16.15, 16.4, 0.3, 6.0, 5.75, 10.37),
    3: (174.61, 7.07, 66.06, 0.5, 0.3, 10.0, 10.12, 4.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.170654, -1.59984e-06, 4.66232e-07, -2.65617e-08, 5.99053e-10),
    16: (609.888, 1.36395e-04, 1.04661e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (120.955, 1.8, (1.834, 37.2)),  # 1
        (50.855, 6.0, (1.497, 81.5)),
        (-166.914, 0.2, None),
        (42.729, 3.5, (1.59282, 68.6)),
        (111.562, d5, None),  # 5
        (89.467, 1.0, (2.00069, 25.5)),
        (8.554, 3.1, None),
        (41.06, 0.7, (1.59282, 68.6)),
        (13.775, 2.0, None),
        (-62.882, 0.7, (1.804, 46.6)),  # 10
        (31.341, 0.2, None),
        (16.557, 1.8, (1.95906, 17.5)),
        (259.772, d13, None),
        (INF, d14, None),  # 14: stop
        (9.507, 3.3, (1.55332, 71.7)),  # 15
        (-135.668, 2.0, None),
        (23.658, 1.3, (1.83481, 42.7)),
        (6.156, 2.9, (1.497, 81.5)),
        (-61.576, 0.3, None),
        (INF, d20, None),  # 20
        (-57.6, 2.0, (1.48749, 70.2)),
        (-41.437, d22, None),
        (-40.175, 0.7, (1.48749, 70.2)),
        (34.105, 2.0, None),
        (27.212, 2.3, (1.83481, 42.7)),  # 25
        (-11.336, 0.6, (1.84666, 23.8)),
        (-70.283, d27, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9057869B2/example-4")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
print(json.dumps(out))

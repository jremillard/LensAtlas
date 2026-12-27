"""US9453992B2/example-1: zoom lens, 16 elements, 3.71 to 315 mm, f/3.3 to 7.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d15, d16, d23, d26, d29
    1: (3.71, 3.3, 0.75, 32.61, 12.23, 2.56, 5.29, 9.69),
    2: (35.49, 4.98, 44.03, 6.77, 1.42, 8.63, 10.12, 25.2),
    3: (315.0, 7.5, 70.55, 0.42, 0.72, 7.66, 32.0, 7.0),
}

ASPHERES = {  # surface: K, A4, A6
    17: (-3.07501, 1.80616e-04, -1.99657e-06),
    18: (0.0, 6.32826e-05, -1.53078e-06),
}  # fmt: skip


def rows(d7, d15, d16, d23, d26, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (97.047, 1.45, (1.883, 40.8)),  # 1
        (53.453, 5.75, (1.43875, 94.9)),
        (1706.344, 0.05, None),
        (55.398, 4.25, (1.43875, 94.9)),
        (285.779, 0.05, None),  # 5
        (70.212, 3.05, (1.43875, 94.9)),
        (257.657, d7, None),
        (297.982, 0.75, (1.883, 40.8)),
        (8.039, 3.68, None),
        (77.382, 0.6, (1.804, 46.6)),  # 10
        (19.994, 1.79, None),
        (-32.164, 0.6, (1.91082, 35.3)),
        (53.155, 0.1, None),
        (20.194, 1.95, (1.95906, 17.5)),
        (-168.028, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (11.773, 2.6, (1.55332, 71.7)),
        (229.074, 2.14, None),
        (14.958, 0.6, (1.804, 46.6)),
        (10.906, 0.42, None),  # 20
        (16.74, 0.6, (2.0033, 28.3)),
        (10.647, 2.55, (1.497, 81.5)),
        (-16.45, d23, None),
        (-142.611, 0.5, (1.7859, 44.2)),
        (11.0, 1.1, (1.69895, 30.1)),  # 25
        (28.141, d26, None),
        (21.379, 3.25, (1.51823, 58.9)),
        (-13.751, 0.5, (2.00069, 25.5)),
        (-21.144, d29, None),
        (INF, 0.8, (1.51633, 64.1)),  # 30
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9453992B2/example-1")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
print(json.dumps(out))

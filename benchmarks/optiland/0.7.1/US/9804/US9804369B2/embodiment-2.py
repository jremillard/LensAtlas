"""US9804369B2/embodiment-2: zoom lens, 12 elements, 5.62 to 129.22 mm, f/1.65 to 3.5. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d20, d23
    1: (5.62, 1.65, 38.68, 0.6, 34.95, 6.71, 10.89, 9.47),
    2: (45.7, 3.17, 5.62, 28.41, 7.14, 3.64, 6.54, 16.87),
    3: (129.22, 3.5, 1.99, 34.52, 1.04, 1.0, 20.03, 6.04),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    17: (-0.95739, 1.37191e-05, 0.0, 9.43502e-07, 0.0, 8.8144e-09, 0.0),
    18: (-15.0396, 2.99426e-05, 0.0, 2.20054e-06, 0.0, -4.82016e-09, 0.0),
    21: (-0.24887, 0.0, -4.40444e-06, 0.0, 7.36682e-09, 0.0, 5.76115e-10),
}  # fmt: skip


def rows(d7, d15, d16, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (76.044, 1.7, (1.85478, 24.8)),  # 1
        (44.859, 8.08, (1.497, 81.5)),
        (445.709, 0.21, None),
        (45.918, 5.07, (1.497, 81.5)),
        (210.585, 0.14, None),  # 5
        (41.227, 3.17, (1.6968, 55.5)),
        (88.862, d7, None),
        (125.485, 0.7, (1.95375, 32.3)),
        (9.448, 3.33, None),
        (66.994, 0.6, (1.83481, 42.7)),  # 10
        (19.181, 2.69, None),
        (-20.299, 0.6, (1.83481, 42.7)),
        (3199.02, 0.15, None),
        (33.079, 2.16, (1.95906, 17.5)),
        (-46.222, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (12.189, 5.17, (1.58313, 59.5)),
        (-50.49, 2.45, None),
        (19.252, 0.7, (2.00069, 25.5)),
        (10.749, d20, None),  # 20
        (18.657, 4.0, (1.55332, 71.7)),
        (-13.126, 0.7, (2.00069, 25.5)),
        (-21.373, d23, None),
        (INF, 2.08, (1.515, 70)),
        (INF, 3.8, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9804369B2/embodiment-2")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

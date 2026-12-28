"""US8331034B2/embodiment-2: zoom lens, 11 elements, 5.15 to 137.95 mm, f/2.87 to 5.36. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d18, d20, d22
    1: (5.15, 2.87, 37.8, 0.7, 31.03, 10.04, 4.14, 3.44, 8.97),
    2: (8.75, 3.34, 24.7, 5.22, 18.99, 7.04, 4.11, 4.33, 12.82),
    3: (26.81, 3.87, 8.17, 27.37, 4.99, 8.2, 1.74, 4.81, 22.51),
    4: (137.95, 5.36, 1.59, 47.09, 1.71, 1.31, 7.15, 16.58, 9.14),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.292836, -6.68119e-05, -4.40175e-08, -2.6321e-09),
    14: (-10.0023, 5.42174e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d20, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (80.182, 1.3, (1.8061, 33.3)),  # 1
        (40.624, 4.45, (1.497, 81.5)),
        (-170.485, 0.15, None),
        (34.906, 3.03, (1.48749, 70.2)),
        (119.592, d5, None),  # 5
        (173.754, 0.8, (1.883, 40.8)),
        (8.185, 4.05, None),
        (-27.621, 0.65, (1.713, 53.9)),
        (38.562, 0.15, None),
        (16.494, 1.88, (1.94595, 18)),  # 10
        (60.078, d11, None),
        (INF, d12, None),  # 12: stop
        (9.219, 2.84, (1.58313, 59.4)),
        (-108.583, 2.3, None),
        (20.56, 0.7, (1.84666, 23.9)),  # 15
        (8.647, 0.81, None),
        (25.715, 1.83, (1.48749, 70.2)),
        (-20.447, d18, None),
        (-484.878, 0.7, (1.48749, 70.2)),
        (21.397, d20, None),  # 20
        (15.939, 1.6, (1.48749, 70.2)),
        (420.512, d22, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8331034B2/embodiment-2")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

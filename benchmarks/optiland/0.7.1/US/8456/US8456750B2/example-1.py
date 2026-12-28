"""US8456750B2/example-1: zoom lens, 6 elements, 4.066 to 16.287 mm, f/2.89 to 6.58. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10
    1: (4.066, 2.89, 40.34, 10.235, 4.634),
    2: (8.138, 4.11, 22.19, 3.777, 9.057),
    3: (16.287, 6.58, 11.28, 0.55, 17.907),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (7.376, 1.4185e-05, -8.9566e-05, 2.5963e-06, -4.9331e-07),
    4: (0.0, -6.7661e-04, -9.6376e-06, -1.1201e-05, 4.5821e-07),
    6: (-0.404, -8.2878e-04, 7.8992e-06, -4.2921e-06, 1e-15),
    12: (0.0, 4.1828e-04, -6.7654e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-64.7052, 0.7, (1.755, 52.3)),  # 1
        (4.0284, 1.15, None),
        (10.1654, 1.75, (1.6074, 27)),
        (-78.7392, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.841, 1.6, (1.76802, 49.2)),
        (-6.5341, 0.4, (1.84666, 23.8)),
        (-18.0569, 0.1, None),
        (5.399, 1.0, (1.6074, 27)),
        (2.648, d10, None),  # 10
        (32.1069, 1.55, (1.5311, 56)),
        (-10.9293, 1.422, None),
        (INF, 0.71, (1.5168, 64.1)),
        (INF, 0.9, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8456750B2/example-1")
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US12724253B2/example-1: zoom lens, 11 elements, 3.62 to 17.81 mm, f/1.44 to 2.58. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d19
    1: (3.62, 1.44, 56.26, 30.63, 0.96, 0.98),
    2: (9.96, 2.19, None, 8.04, 2.18, 9.71),
    3: (17.81, 2.58, None, 1.31, 8.9, 12.94),
}

ASPHERES = {  # surface: K, A4
    8: (-1.57466, 0.0),
    9: (0.0, 5.62163e-05),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (72.527, 0.93, (1.59522, 67.7)),  # 1
        (11.379, 5.79, None),
        (-27.255, 0.67, (1.72916, 54.7)),
        (13.849, 0.2, None),
        (14.878, 2.22, (1.95906, 17.5)),  # 5
        (34.667, d6, None),
        (INF, 0.1, None),  # 7: stop
        (13.773, 5.1, (1.55332, 71.7)),
        (-36.742, 0.17, None),
        (16.256, 3.33, (1.95375, 32.3)),  # 10
        (-26.737, 0.6, (1.85478, 24.8)),
        (9.491, 4.2, None),
        (15.713, 0.6, (1.85478, 24.8)),
        (12.031, 4.66, (1.59522, 67.7)),
        (-17.062, d15, None),  # 15
        (-17.547, 0.82, (1.95906, 17.5)),
        (-13.209, 1.16, None),
        (-10.722, 0.6, (1.6727, 32.1)),
        (-29.412, d19, None),
        (9.948, 0.88, (1.8919, 37.1)),  # 20
        (12.792, 2.61, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12724253B2/example-1")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

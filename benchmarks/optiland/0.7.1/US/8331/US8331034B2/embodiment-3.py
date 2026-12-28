"""US8331034B2/embodiment-3: zoom lens, 12 elements, 5.15 to 103 mm, f/2.87 to 5.35. Optiland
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
    1: (5.15, 2.87, 37.8, 0.78, 34.34, 10.03, 2.0, 4.2, 7.38),
    2: (8.79, 3.38, 24.7, 6.11, 21.31, 6.37, 1.79, 6.1, 10.22),
    3: (23.03, 3.85, 9.53, 25.69, 7.83, 5.76, 2.68, 5.91, 15.8),
    4: (103.0, 5.35, 2.14, 48.39, 1.87, 1.4, 7.04, 14.77, 8.09),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.527858, -1.60043e-04, -1.04638e-06, -2.61534e-08),
    14: (-10.0023, 5.73948e-05, 0.0, 0.0),
    23: (-264122.0, -9.88034e-05, 3.99352e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d20, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (78.086, 1.6, (1.90366, 31.3)),  # 1
        (39.847, 3.67, (1.59282, 68.6)),
        (418.743, 0.18, None),
        (45.41, 2.94, (1.60311, 60.6)),
        (366.835, d5, None),  # 5
        (86.051, 1.0, (1.883, 40.8)),
        (8.932, 4.86, None),
        (-23.483, 0.7, (1.713, 53.9)),
        (79.273, 0.16, None),
        (20.553, 2.14, (1.94595, 18)),  # 10
        (91.399, d11, None),
        (INF, d12, None),  # 12: stop
        (9.821, 2.95, (1.58313, 59.4)),
        (-100.82, 2.81, None),
        (21.92, 0.7, (1.84666, 23.9)),  # 15
        (8.977, 0.65, None),
        (18.44, 2.03, (1.48749, 70.2)),
        (-21.144, d18, None),
        (-213.307, 0.7, (1.48749, 70.2)),
        (21.591, d20, None),  # 20
        (15.322, 1.65, (1.48749, 70.2)),
        (137.623, d22, None),
        (-362.086, 0.8, (1.55332, 71.7)),
        (132.929, 1.0, None),
        (INF, 0.8, (1.51633, 64.1)),  # 25
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8331034B2/embodiment-3")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

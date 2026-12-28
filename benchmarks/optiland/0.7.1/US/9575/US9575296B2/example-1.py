"""US9575296B2/example-1: zoom lens, 9 elements, 2.84 to 6.54 mm, f/1.24 to 1.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d8, d17
    1: (2.84, 1.24, 46.57, 16.6, 3.68, 2.68),
    2: (4.32, 1.46, 34.78, 8.22, 2.27, 4.09),
    3: (6.54, 1.79, 24.65, 3.97, 0.15, 6.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.686073, -3.0475e-04, -1.59282e-06, 2.20598e-07, -1.37235e-08),
    10: (-114.143, 2.71603e-04, 9.84372e-06, 7.07373e-08, -6.77491e-09),
    15: (1.61114, -3.13703e-04, 5.60899e-07, -5.19513e-07, 2.40838e-08),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (17.569, 0.9, (2.001, 29.1)),  # 1
        (7.348, 7.15, None),
        (-21.372, 0.6, (1.83481, 42.7)),
        (201.467, 0.15, None),
        (38.561, 0.6, (1.713, 53.9)),  # 5
        (14.235, 2.7, (1.94595, 18)),
        (72.218, d7, None),
        (INF, d8, None),  # 8: stop
        (11.292, 2.5, (1.58313, 59.4)),
        (-46.529, 0.15, None),  # 10
        (12.168, 4.1, (1.456, 90.3)),
        (-9.11, 0.15, None),
        (12.888, 0.6, (1.80809, 22.8)),
        (4.905, 1.34, None),
        (8.576, 3.12, (1.85135, 40.1)),  # 15
        (-6.839, 0.7, (1.6727, 32.1)),
        (9.737, d17, None),
        (INF, 2.0, (1.52, 61.4)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9575296B2/example-1")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US12724253B2/example-2: zoom lens, 9 elements, 3.48 to 17.13 mm, f/1.44 to 2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, half field, d5, d13, d15
    1: (3.48, 1.44, 57.33, 32.71, 1.78, 1.07),
    2: (9.74, 2.23, None, 7.52, 2.53, 9.45),
    3: (17.13, 2.58, None, 0.78, 10.59, 10.51),
}

ASPHERES = {  # surface: K, A4
    3: (1.28585, 2.45808e-05),
    7: (-1.93828, 7.55192e-05),
    8: (-0.90892, 9.41364e-05),
    15: (-1.09444, 4.35236e-05),
}  # fmt: skip


def rows(d5, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (56.058, 0.98, (1.6968, 55.5)),  # 1
        (9.735, 7.38, None),
        (-24.519, 0.68, (1.76802, 49.2)),
        (27.444, 2.1, (1.95906, 17.5)),
        (1715.781, d5, None),  # 5
        (INF, 0.08, None),  # 6: stop
        (11.055, 3.68, (1.59201, 67)),
        (-39.998, 0.87, None),
        (23.181, 3.61, (2.001, 29.1)),
        (-14.983, 0.6, (1.85478, 24.8)),  # 10
        (8.242, 2.91, None),
        (13.11, 3.96, (1.497, 81.5)),
        (-15.918, d13, None),
        (-20.364, 0.91, (1.4971, 81.6)),
        (-36.032, d15, None),  # 15
        (10.707, 1.59, (1.6968, 55.5)),
        (11.851, 2.61, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12724253B2/example-2")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

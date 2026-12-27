"""US8537268B2/embodiment-3: zoom lens, 8 elements, 4.65 to 10.322 mm, f/2.48 to 3.5. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d9, d14, d16, d18
    1: (4.6502, 2.48, 49.1915, 23.3667, 2.9646, 4.1966, 2.55, 0.878357),
    2: (6.9287, 2.87, None, 10.9098, 2.9961, 5.3215, 3.7255, 0.883357),
    3: (10.322, 3.5, None, 3.9002, 1.9334, 8.586, 4.4744, 0.858672),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.22698, 1.07714e-04, 8.55227e-07, -5.06893e-09, 5.51366e-11, 0.0),
    3: (0.0, -3.13513e-05, 1.0807e-07, 0.0, 0.0, 0.0),
    5: (-0.638079, -3.99372e-06, -5.89749e-06, 4.15242e-07, -1.7789e-08, 0.0),
    11: (0.0, -5.90024e-04, 1.0702e-05, -1.90848e-06, 1.19941e-07, 0.0),
    16: (0.0, 6.48889e-05, 2.05259e-05, -2.2374e-06, 9.49245e-08, -1.48319e-09),
}  # fmt: skip


def rows(d4, d9, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (250.0, 2.018, (1.68966, 53)),  # 1
        (6.734, 5.75, None),
        (13.795, 1.594, (1.99537, 20.7)),
        (19.277, d4, None),
        (7.866, 1.573, (1.8047, 41)),  # 5
        (-45.606, 0.704, None),
        (-268.86, 0.829, (1.835, 43)),
        (382.849, 0.441, (1.80518, 25.5)),
        (6.888, d9, None),
        (INF, 0.3, None),  # 10: stop
        (8.049, 2.65, (1.68863, 52.8)),
        (-12.766, 0.3, None),
        (36.015, 0.7, (1.72825, 28.3)),
        (6.552, d14, None),
        (12.088, 2.3, (1.51443, 63.3)),  # 15
        (-244.813, d16, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8537268B2/embodiment-3")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

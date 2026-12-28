"""US9575296B2/example-4: zoom lens, 9 elements, 2.59 to 5.94 mm, f/1.25 to 1.82. Optiland 0.7.1.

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
    1: (2.59, 1.25, 49.61, 16.27, 4.94, 3.88),
    2: (3.93, 1.46, 37.73, 8.26, 3.18, 5.64),
    3: (5.94, 1.82, 27.09, 4.51, 0.55, 8.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.82666, -2.67156e-04, -2.86003e-06, 1.26883e-07, -5.69068e-09),
    10: (-67.0555, 1.33759e-04, 5.71826e-06, 2.57656e-08, -3.10014e-09),
    15: (0.0, -7.4933e-05, 2.8689e-08, -2.73099e-07, 1.14677e-08),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (24.341, 1.05, (2.001, 29.1)),  # 1
        (7.35, 7.01, None),
        (-24.345, 0.7, (1.7725, 49.6)),
        (23.447, 0.71, None),
        (24.178, 0.65, (1.7725, 49.6)),  # 5
        (13.991, 2.24, (1.94595, 18)),
        (123.813, d7, None),
        (INF, d8, None),  # 8: stop
        (10.671, 2.86, (1.55332, 71.7)),
        (-34.862, 0.15, None),  # 10
        (15.038, 4.26, (1.43875, 94.9)),
        (-10.644, 0.15, None),
        (21.294, 0.55, (1.80518, 25.4)),
        (6.546, 1.18, None),
        (12.081, 3.48, (1.76802, 49.2)),  # 15
        (-6.369, 0.6, (1.64769, 33.8)),
        (27.848, d17, None),
        (INF, 2.0, (1.52, 61.4)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9575296B2/example-4")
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

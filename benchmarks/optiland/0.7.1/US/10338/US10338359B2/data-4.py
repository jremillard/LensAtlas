"""US10338359B2/data-4: zoom lens, 14 elements, 3.93 to 153.51 mm, f/1.65 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d23, d25
    1: (3.93, 1.65, 40.4, 0.6, 30.23, 5.89, 3.79, 2.69),
    2: (38.53, 3.0, None, 24.73, 6.1, 1.69, 8.22, 2.46),
    3: (153.51, 4.9, None, 30.03, 0.8, 0.6, 1.9, 9.88),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.875166, 1.75023e-05, -1.02628e-08, -8.89143e-10, 7.90532e-12),
    22: (0.343978, -2.9673e-04, -5.98295e-06, 6.36801e-08, -2.77317e-09),
    23: (1.54412, 9.10712e-05, -5.62864e-06, 1.81095e-07, -3.72419e-09),
}  # fmt: skip


def rows(d7, d15, d16, d23, d25):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (62.576, 1.3, (1.85478, 24.8)),  # 1
        (37.07, 4.95, (1.497, 81.5)),
        (252.281, 0.15, None),
        (41.949, 2.92, (1.59522, 67.7)),
        (151.204, 0.1, None),  # 5
        (30.883, 3.01, (1.59522, 67.7)),
        (75.09, d7, None),
        (83.213, 0.6, (1.95375, 32.3)),
        (7.196, 2.77, None),
        (34.663, 0.5, (1.804, 46.6)),  # 10
        (12.136, 2.33, None),
        (-18.151, 0.5, (1.7725, 49.6)),
        (57.022, 0.1, None),
        (20.195, 2.03, (1.95906, 17.5)),
        (-58.079, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (12.268, 3.27, (1.7645, 49.1)),
        (162.077, 5.16, None),
        (21.45, 0.45, (2.001, 29.1)),
        (6.779, 3.06, (1.497, 81.5)),  # 20
        (32.75, 1.11, None),
        (8.568, 3.25, (1.497, 81.5)),
        (-16.698, d23, None),
        (-97.247, 0.4, (1.95375, 32.3)),
        (8.073, d25, None),  # 25
        (14.299, 2.14, (1.76182, 26.5)),
        (-19.21, 2.29, None),
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10338359B2/data-4")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

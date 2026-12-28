"""US8964303B2/example-1: zoom lens, 10 elements, 2.89 to 91.57 mm, f/1.85 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d18
    1: (2.89, 1.85, 31.37, 0.5, 26.95, 7.85, 7.28),
    2: (25.27, 3.97, 3.64, 20.28, 7.17, 2.9, 12.23),
    3: (91.57, 4.5, 1.01, 25.22, 2.23, 12.59, 2.54),
}

ASPHERES = {  # surface: K, A4
    15: (-7.42118, 1.23507e-04),
}  # fmt: skip


def rows(d5, d11, d15, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (44.94, 1.05, (1.84666, 23.9)),  # 1
        (23.862, 4.3, (1.60311, 60.6)),
        (-473.951, 0.17, None),
        (22.08, 2.4, (1.713, 53.9)),
        (51.21, d5, None),  # 5
        (24.701, 0.6, (1.804, 46.6)),
        (4.65, 3.2, None),
        (-21.24, 0.6, (1.804, 46.6)),
        (11.919, 0.55, None),
        (9.756, 1.45, (1.95906, 17.5)),  # 10
        (27.784, d11, None),
        (INF, 0.9, None),  # 12: stop
        (12.152, 0.6, (1.95906, 17.5)),
        (9.697, 2.35, (1.58313, 59.4)),
        (-39.554, d15, None),  # 15
        (9.358, 0.6, (1.90366, 31.3)),
        (5.83, 2.52, (1.48749, 70.2)),
        (-17.932, d18, None),
        (INF, 1.63, (1.51633, 64.1)),
        (INF, 1.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8964303B2/example-1")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US10908400B2/example-5: zoom lens, 9 elements, 2.24 to 11.32 mm, f/1.44 to 2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d17
    1: (2.24, 1.44, 40.9, 1.45, 9.97, 7.14, 1.59),
    2: (7.19, 1.99, None, 9.91, 1.5, 4.2, 4.52),
    3: (11.32, 2.57, None, 10.28, 1.14, 1.27, 7.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -9.59138e-04, -2.19822e-05, 8.83253e-07, -1.1495e-07, 1.31146e-09),
    12: (0.0, 7.23489e-04, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (25.95, 3.47, (1.7725, 49.6)),  # 1
        (-71.297, 0.7, (1.95906, 17.5)),
        (-739.279, d3, None),
        (-79.464, 0.4, (1.91082, 35.3)),
        (4.712, 2.02, None),  # 5
        (-11.253, 0.35, (1.74594, 51.7)),
        (27.212, 0.39, None),
        (13.815, 1.08, (1.95906, 17.5)),
        (-82.72, d9, None),
        (INF, d10, None),  # 10: stop
        (4.809, 2.78, (1.55332, 71.7)),
        (-12.538, 0.15, None),
        (5.611, 2.01, (1.49222, 72.7)),
        (-30.351, 0.35, (1.98593, 30.4)),
        (3.583, 0.86, None),  # 15
        (5.802, 1.71, (1.62894, 59.2)),
        (-11.595, d17, None),
        (INF, 1.1, (1.51633, 64.1)),
        (INF, 1.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10908400B2/example-5")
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

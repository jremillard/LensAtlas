"""US7764444B2/example-9: zoom lens, 5 elements, 5.77 to 22.2 mm, f/3.04 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (5.77, 3.04, 38.185, 20.24, 3.81, 3.2),
    2: (11.0, 4.05, None, 8.65, 2.2, 8.85),
    3: (22.2, 6.0, None, 1.4, 16.16, 3.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.07, 1.04782e-04, -9.4246e-07, -2.19062e-08, -1.45852e-10),
    6: (-0.344, 2.04765e-04, 1.98087e-05, -6.19156e-07, -4.4294e-10),
    9: (0.0, 2.52512e-03, 1.8733e-04, -6.26204e-06, 3.08865e-06),
    11: (0.0, 5.64501e-05, -1.07705e-05, 7.149e-07, 0.0),
    12: (0.0, 2.86668e-04, -8.42968e-05, 7.45066e-06, -2.2348e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-33.484, 0.5, (1.834, 37.16)),  # 1
        (5.595, 1.42, None),
        (11.01, 2.0, (2.00069, 25.46)),
        (107.688, d4, None),
        (INF, -0.51, None),  # 5: stop
        (4.3, 4.19, (1.53113, 55.3)),
        (-9.02, 0.1, None),
        (-14.233, 0.7, (1.84666, 23.78)),
        (17.259, 0.46, None),
        (INF, d10, None),  # 10
        (50.115, 2.44, (1.53113, 55.3)),
        (29.672, d12, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7764444B2/example-9")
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

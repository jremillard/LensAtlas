"""US7589908B2/example-8: zoom lens, 12 elements, 4.1 to 64 mm, f/1.85 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d23
    1: (4.1, 1.85, 33.18, 0.7, 20.12, 1.0, 7.75, 2.63),
    2: (15.42, 2.7, 9.86, 12.68, 5.03, 4.1, 1.83, 8.56),
    3: (64.0, 3.0, 2.4, 19.87, 0.7, 4.22, 8.44, 1.95),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.294904, -6.73498e-05, 5.89193e-07, -1.03967e-08),
    13: (-2.99197, 1.15822e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (34.506, 1.1, (1.84666, 23.9)),  # 1
        (20.951, 4.5, (1.48749, 70.2)),
        (-564.191, 0.18, None),
        (20.521, 3.05, (1.6968, 55.5)),
        (69.656, d5, None),  # 5
        (55.663, 0.7, (1.883, 40.8)),
        (5.235, 2.4, None),
        (-15.762, 0.6, (1.713, 53.9)),
        (14.766, 0.6, None),
        (11.57, 1.4, (1.94595, 18)),  # 10
        (55.212, d11, None),
        (10.149, 2.9, (1.48749, 70.2)),
        (-23.214, 1.3, None),
        (INF, 2.2, None),  # 14: stop
        (512.617, 0.6, (1.80518, 25.4)),  # 15
        (13.042, 0.3, None),
        (38.054, 1.6, (1.6968, 55.5)),
        (-19.816, d18, None),
        (20.525, 1.2, (1.48749, 70.2)),
        (37.884, d20, None),  # 20
        (14.513, 2.1, (1.6968, 55.5)),
        (-14.53, 0.55, (1.84666, 23.9)),
        (-42.35, d23, None),
        (INF, 2.5, (1.51633, 64.1)),
        (INF, 1.22, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7589908B2/example-8")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

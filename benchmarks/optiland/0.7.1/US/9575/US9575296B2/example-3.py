"""US9575296B2/example-3: zoom lens, 10 elements, 2.65 to 6.12 mm, f/1.24 to 1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d8, d18
    1: (2.65, 1.24, 48.53, 13.26, 4.67, 2.73),
    2: (4.04, 1.46, 36.6, 6.5, 2.86, 4.54),
    3: (6.12, 1.9, 26.11, 3.65, 0.15, 7.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.998229, -2.24918e-04, 1.13961e-06, 1.08949e-07, -8.62967e-09, 1.56632e-23),
    10: (-77.2107, 2.3668e-04, 1.04466e-05, 4.78774e-08, -6.14514e-09, 0.0),
}  # fmt: skip


def rows(d7, d8, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (21.593, 1.0, (2.001, 29.1)),  # 1
        (7.052, 7.65, None),
        (-19.072, 0.75, (1.6516, 58.5)),
        (26.591, 0.57, None),
        (30.135, 0.7, (1.60311, 60.6)),  # 5
        (14.131, 1.99, (1.94595, 18)),
        (60.753, d7, None),
        (INF, d8, None),  # 8: stop
        (11.625, 2.8, (1.55332, 71.7)),
        (-36.871, 0.15, None),  # 10
        (14.886, 4.5, (1.43875, 94.9)),
        (-9.332, 0.15, None),
        (14.679, 0.6, (1.90366, 31.3)),
        (5.065, 1.68, (1.60311, 60.6)),
        (6.777, 1.35, None),  # 15
        (9.963, 2.73, (1.83481, 42.7)),
        (-6.576, 0.75, (1.7552, 27.5)),
        (19.244, d18, None),
        (INF, 2.0, (1.52, 61.4)),
        (INF, 0.45, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9575296B2/example-3")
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

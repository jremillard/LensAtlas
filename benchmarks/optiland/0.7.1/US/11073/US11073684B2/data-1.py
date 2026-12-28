"""US11073684B2/data-1: zoom lens, 11 elements, 17.52 to 58.59 mm, f/3.3 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d19, d21
    1: (17.52, 3.3, 29.71, 1.0, 22.16, 6.5, 1.35, 35.15),
    2: (35.37, 4.63, 15.79, 13.15, 8.55, 6.83, 0.91, 52.16),
    3: (58.59, 5.5, 9.69, 29.09, 3.81, 6.4, 0.78, 63.16),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 4.75383e-06, -2.99582e-08, -3.56889e-10),
    13: (0.0, -1.72486e-05, -3.11927e-09, -1.97961e-09),
    21: (0.0, 9.34164e-05, 2.72542e-07, 1.85157e-09),
}  # fmt: skip


def rows(d3, d9, d11, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (62.156, 1.8, (1.90366, 31.3)),  # 1
        (36.268, 7.54, (1.713, 53.9)),
        (-4672.434, d3, None),
        (59.69, 1.2, (1.83481, 42.7)),
        (11.796, 6.97, None),  # 5
        (-30.926, 1.1, (1.55332, 71.7)),
        (26.683, 0.3, None),
        (22.131, 3.21, (1.85478, 24.8)),
        (130.703, d9, None),
        (330.831, 1.9, (1.48749, 70.2)),  # 10
        (-41.976, d11, None),
        (INF, 2.0, None),  # 12: stop
        (12.178, 5.65, (1.55332, 71.7)),
        (-32.945, 0.55, None),
        (-44.85, 1.0, (1.91082, 35.3)),  # 15
        (27.804, 3.05, None),
        (-306.745, 2.07, (1.59551, 39.2)),
        (-24.487, 0.75, (1.83481, 42.7)),
        (102.33, d19, None),
        (25.065, 2.34, (1.58313, 59.4)),  # 20
        (-51.815, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11073684B2/data-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

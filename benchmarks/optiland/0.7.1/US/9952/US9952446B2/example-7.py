"""US9952446B2/example-7: zoom lens, 14 elements, 17.44 to 86.29 mm, f/1.85 to 2.47. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d20, d23
    1: (17.44, 1.85, 9.76, 2.19, 13.45, 2.74, 4.23),
    2: (58.1, 2.22, 2.96, 11.77, 3.87, 5.48, 1.5),
    3: (86.29, 2.47, 1.99, 14.16, 1.48, 0.99, 5.99),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0648237, -4.87956e-05, 4.98814e-08, -1.98583e-10),
    15: (0.0, 8.28321e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d20, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (45.621, 5.5, (1.48749, 70.2)),  # 1
        (-262.608, 0.15, None),
        (26.993, 5.0, (1.497, 81.5)),
        (73.966, 10.15, None),
        (25.972, 4.0, (1.48749, 70.2)),  # 5
        (-237.764, 1.2, (1.85478, 24.8)),
        (27.643, d7, None),
        (54.786, 0.7, (2.001, 29.1)),
        (9.218, 3.05, None),
        (-9.185, 0.7, (1.7725, 49.6)),  # 10
        (18.217, 1.6, (1.95906, 17.5)),
        (-37.555, d12, None),
        (INF, 1.5, None),  # 13: stop
        (12.404, 3.4, (1.6935, 53.2)),
        (-33.298, 0.15, None),  # 15
        (10.31, 2.8, (1.48749, 70.2)),
        (149.183, 0.8, (2.00069, 25.5)),
        (8.616, 1.65, None),
        (15.457, 2.4, (1.6516, 58.5)),
        (-29.305, d20, None),  # 20
        (45.802, 2.4, (1.85478, 24.8)),
        (-10.686, 0.6, (1.91082, 35.3)),
        (12.831, d23, None),
        (11.784, 2.0, (1.804, 46.6)),
        (491.9, 2.02, None),  # 25
        (INF, 2.34, (1.51633, 64.1)),
        (INF, 3.28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9952446B2/example-7")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US9952446B2/example-4: zoom lens, 14 elements, 10.86 to 86.29 mm, f/1.85 to 2.47. Optiland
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
    1: (10.86, 1.85, 15.44, 2.0, 19.17, 0.97, 7.49),
    2: (50.59, 2.16, 3.39, 16.13, 5.03, 6.59, 1.87),
    3: (86.29, 2.47, 1.99, 19.67, 1.5, 0.99, 7.46),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-1.13361, 2.98325e-05, 2.10785e-07, 1.95005e-09),
    15: (0.0, 7.27073e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d20, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (55.22, 5.14, (1.48749, 70.2)),  # 1
        (-146.853, 0.15, None),
        (27.35, 5.05, (1.497, 81.5)),
        (92.976, 3.27, None),
        (36.906, 3.42, (1.48749, 70.2)),  # 5
        (704.212, 1.2, (2.00069, 25.5)),
        (48.594, d7, None),
        (42.924, 0.7, (1.91082, 35.3)),
        (9.395, 4.31, None),
        (-10.577, 0.7, (1.6968, 55.5)),  # 10
        (15.311, 1.49, (1.95906, 17.5)),
        (935.148, d12, None),
        (INF, 1.5, None),  # 13: stop
        (11.81, 3.76, (1.6935, 53.2)),
        (-41.581, 1.15, None),  # 15
        (10.9, 2.78, (1.48749, 70.2)),
        (312.999, 0.8, (2.00069, 25.5)),
        (8.584, 0.72, None),
        (14.327, 2.2, (1.6516, 58.5)),
        (-30.277, d20, None),  # 20
        (24.627, 1.45, (1.94595, 18)),
        (-43.875, 0.6, (2.001, 29.1)),
        (9.814, d23, None),
        (9.524, 2.1, (1.7725, 49.6)),
        (45.611, 2.3, None),  # 25
        (INF, 2.34, (1.51633, 64.1)),
        (INF, 3.23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9952446B2/example-4")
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

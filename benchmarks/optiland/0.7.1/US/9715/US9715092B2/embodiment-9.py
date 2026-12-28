"""US9715092B2/embodiment-9: zoom lens, 10 elements, 1.64 to 8.17 mm, f/1.6 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d20
    1: (1.64, 1.6, None, 26.49, 1.5, 3.39),
    2: (2.74, 1.9, None, 14.07, 5.63, 2.92),
    3: (8.17, 3.5, 28.42, 1.5, 23.45, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.10317, -3.48328e-05, -7.57643e-07, 2.53453e-08, -2.98498e-10),
    11: (0.0, 1.11596e-04, -2.20679e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (27.555, 1.1, (1.788, 47.4)),  # 1
        (11.384, 4.43, None),
        (30.855, 0.75, (1.788, 47.4)),
        (6.896, 6.97, None),
        (-24.295, 0.45, (1.755, 52.3)),  # 5
        (14.538, 0.14, None),
        (12.958, 1.77, (1.95906, 17.5)),
        (48.972, d8, None),
        (INF, 1.0, None),  # 9: stop
        (12.525, 4.76, (1.6935, 53.2)),  # 10
        (144.132, 3.54, None),
        (31.445, 0.4, (1.84666, 23.8)),
        (9.982, 2.68, (1.497, 81.5)),
        (-20.051, 0.15, None),
        (32.875, 1.3, (1.497, 81.5)),  # 15
        (-30.642, d16, None),
        (-29.109, 0.7, (1.7725, 49.6)),
        (-128.985, 1.02, None),
        (13.103, 2.08, (1.497, 81.5)),
        (-41.284, d20, None),  # 20
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9715092B2/embodiment-9")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

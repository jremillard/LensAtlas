"""US9678408B2/example-1: zoom lens, 11 elements, 9 to 42.68 mm, f/2.06 to 4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d16, d18, d20, d22
    1: (9.0, 2.06, 35.71, 0.31, 12.31, 6.83, 2.48, 3.36, 4.64, 3.0),
    2: (22.58, 3.09, 18.73, 10.9, 1.65, 4.03, 1.75, 4.09, 5.27, 10.18),
    3: (42.68, 4.12, 10.47, 18.52, 0.7, 1.23, 1.17, 5.02, 14.56, 8.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.10955e-07, -1.3669e-07, -5.98879e-09, 4.89476e-11),
    11: (0.0, -8.03559e-05, 2.21434e-07, 0.0, 0.0),
    12: (0.0, 1.11462e-05, 4.7815e-07, 1.96917e-09, -1.63267e-11),
    20: (0.0, 9.17733e-05, 4.10444e-07, -2.09626e-08, 2.23093e-10),
}  # fmt: skip


def rows(d3, d9, d10, d16, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (35.308, 0.75, (1.94595, 18)),  # 1
        (27.205, 2.91, (1.8042, 46.5)),
        (172.941, d3, None),
        (123.444, 0.67, (1.7725, 49.6)),
        (9.747, 5.49, None),  # 5
        (-18.661, 0.4, (1.76802, 49.2)),
        (261.996, 0.12, None),
        (54.636, 1.15, (1.95906, 17.5)),
        (-95.03, d9, None),
        (INF, d10, None),  # 10: stop
        (13.563, 2.97, (1.76802, 49.2)),
        (-60.092, 0.1, None),
        (14.068, 1.95, (1.83481, 42.7)),
        (74.969, 0.45, (1.85478, 24.8)),
        (8.737, 2.6, None),  # 15
        (INF, d16, None),
        (15.255, 4.55, (1.497, 81.5)),
        (-12.697, d18, None),
        (-10.432, 0.4, (1.75521, 52.4)),
        (96.817, d20, None),  # 20
        (23.816, 2.94, (1.61469, 52.8)),
        (-63.096, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9678408B2/example-1")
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

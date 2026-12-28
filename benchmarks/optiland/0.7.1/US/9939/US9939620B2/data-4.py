"""US9939620B2/data-4: zoom lens, 13 elements, 4.63 to 179.82 mm, f/1.65 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d21, d24
    1: (4.63, 1.65, 32.91, 0.6, 41.21, 7.37, 12.27),
    2: (9.27, 1.92, 17.92, 15.57, 26.24, 5.11, 14.53),
    3: (38.37, 2.74, 4.47, 32.91, 8.91, 2.74, 16.9),
    4: (179.82, 4.6, 0.96, 40.0, 1.81, 17.2, 2.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (1.77076, -1.35502e-05, 4.01637e-06, 4.26506e-08, 1.16196e-13),
    19: (0.772282, -7.82141e-05, 3.11249e-06, -2.22545e-08, 9.78897e-13),
    22: (-1.06421, -2.53446e-05, -9.86042e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (173.897, 1.5, (1.95375, 32.3)),  # 1
        (59.055, 7.29, (1.497, 81.5)),
        (-226.123, 0.15, None),
        (56.71, 5.16, (1.497, 81.5)),
        (2867.002, 0.1, None),  # 5
        (36.896, 3.99, (1.59522, 67.7)),
        (90.14, d7, None),
        (59.875, 0.55, (2.001, 29.1)),
        (8.694, 3.71, None),
        (-45.667, 0.5, (1.91082, 35.3)),  # 10
        (23.405, 0.95, None),
        (17.986, 3.2, (1.95906, 17.5)),
        (-53.953, 0.5, (1.91082, 35.3)),
        (114.496, d14, None),
        (INF, 1.0, None),  # 15: stop
        (15.956, 2.95, (1.713, 53.9)),
        (234.501, 9.73, None),
        (-12.566, 1.0, (1.88202, 37.2)),
        (20.502, 0.88, None),
        (24.793, 4.6, (1.497, 81.5)),  # 20
        (-10.96, d21, None),
        (15.267, 5.63, (1.4971, 81.6)),
        (-17.464, 0.6, (1.92286, 18.9)),
        (-20.426, d24, None),
        (INF, 1.44, (1.51633, 64.1)),  # 25
        (INF, 3.81, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9939620B2/data-4")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

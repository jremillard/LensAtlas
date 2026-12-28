"""US8824059B2/table-5: zoom lens, 9 elements, 5.14 to 14.74 mm, f/2.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d9, d17, d21
    1: (5.14, 2.8, 46.0, 6.497, 21.017, 9.095, 0.52894),
    2: (10.0, 3.7, 25.5, 5.02, 6.322, 14.874, 0.528637),
    3: (14.74, 4.6, 17.7, 4.786, 1.248, 20.293, 0.528543),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -7.579e-05, -4.421e-07, -6.869e-10),
    11: (0.0, -7.645e-05, -1.958e-06, 0.0),
    12: (0.0, 4.118e-04, -1.118e-05, 2.984e-07),
    16: (0.0, 6.414e-04, -2.244e-05, 0.0),
    17: (0.0, 7.262e-04, 2.979e-06, 0.0),
}  # fmt: skip


def rows(d7, d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (31.338, 1.637, (1.7725, 49.6)),  # 1
        (17.683, 0.2, (1.52972, 42.7)),
        (13.647, 1.2, None),
        (22.448, 1.1, (1.804, 46.6)),
        (11.991, 2.493, None),  # 5
        (95.478, 1.1, (1.6968, 55.5)),
        (10.0, d7, None),
        (18.21, 2.333, (1.84666, 23.8)),
        (47.461, d9, None),
        (INF, 1.0, None),  # 10: stop
        (7.409, 5.525, (1.49507, 82.1)),
        (-41.77, 0.236, None),
        (15.675, 2.146, (1.497, 81.6)),
        (-14.431, 2.02, (1.834, 37.3)),
        (9.637, 0.34, None),  # 15
        (14.107, 1.968, (1.54939, 62.3)),
        (-19.604, d17, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.62, None),
        (INF, 0.5, (1.51633, 64.1)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8824059B2/table-5")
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

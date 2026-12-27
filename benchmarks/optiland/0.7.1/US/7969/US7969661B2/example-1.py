"""US7969661B2/example-1: zoom lens, 9 elements, 14.29 to 41.19 mm, f/3.63 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d16
    1: (14.29, 3.63, 41.6, 30.536, 12.365),
    2: (24.24, 4.48, None, 12.468, 24.006),
    3: (41.19, 5.76, None, 1.81, 43.987),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (2.0761, 9.4881e-05, -1.0061e-06, 5.5441e-09, -1.5976e-11),
    4: (0.0, 6.6885e-05, -1.3641e-06, 7.5439e-09, -3.0175e-11),
    17: (-3.3181, 5.1432e-05, -6.3896e-08, -1.7711e-10, 0.0),
    18: (-1.92, 8.7907e-05, -8.3092e-08, -1.11376e-10, 2.4384e-13),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (622.057, 1.95, (1.7725, 49.6)),  # 1
        (16.257, 1.163, None),
        (24.068, 2.0, (1.52542, 55.78)),
        (13.129, 5.26, None),
        (20.929, 3.122, (1.84666, 23.78)),  # 5
        (35.453, d6, None),
        (21.231, 2.719, (1.83481, 42.71)),
        (INF, 3.245, None),
        (INF, 0.9, None),  # 9: stop
        (19.264, 3.39, (1.497, 81.54)),  # 10
        (-19.264, 1.615, (1.90366, 31.32)),
        (19.264, 3.564, None),
        (-357.683, 2.113, (1.70154, 41.24)),
        (-29.309, 1.672, None),
        (88.348, 2.652, (1.51823, 58.9)),  # 15
        (-41.868, d16, None),
        (-25.613, 2.2, (1.52542, 55.78)),
        (-23.984, 11.3, None),
        (INF, 4.082, (1.51633, 64.14)),
        (INF, 0.745, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7969661B2/example-1")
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
    # From surface 18, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

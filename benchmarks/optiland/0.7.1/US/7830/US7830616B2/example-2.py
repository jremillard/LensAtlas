"""US7830616B2/example-2: zoom lens, 6 elements, 6.87 to 22.73 mm, f/3.4 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10
    1: (6.87, 3.4, 32.2, 11.06, 5.04),
    2: (12.52, 4.7, None, 4.36, 9.77),
    3: (22.73, 7.0, None, 0.7, 18.34),
}

ASPHERES = {  # surface: K, A4, A6
    6: (-1.11, -5.0227e-05, -7.0139e-05),
    7: (-2.27, 7.1409e-05, -6.6841e-05),
    11: (0.0, 1.2722e-03, -1.1511e-05),
    12: (0.0, 1.8659e-03, -2.7555e-05),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (42.2063, 0.8, (1.816, 46.6)),  # 1
        (6.0003, 1.8, None),
        (6.7256, 1.3, (1.8467, 23.8)),
        (9.2556, d4, None),
        (INF, 0.0, None),  # 5: stop
        (5.0409, 1.4, (1.592, 67.1)),
        (-15.4552, 0.1, None),
        (6.6848, 1.5, (1.804, 46.6)),
        (-8.6299, 0.6, (1.801, 35)),
        (3.1049, d10, None),  # 10
        (138.9665, 1.9, (1.5327, 56.2)),
        (-10.8596, 2.3, None),
        (INF, 0.3, (1.5444, 70.5)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5163, 64.1)),  # 15
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7830616B2/example-2")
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

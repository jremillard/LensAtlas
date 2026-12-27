"""US7830616B2/example-6: zoom lens, 6 elements, 6.52 to 24.57 mm, f/3 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (6.52, 3.0, 34.0, 11.14, 3.73, 2.96),
    2: (12.66, 4.4, None, 4.14, 9.59, 2.42),
    3: (24.57, 7.0, None, 0.51, 19.82, 1.49),
}

ASPHERES = {  # surface: K, A4, A6
    6: (-1.08, -8.3013e-05, -4.2461e-06),
    11: (0.0, 8.8326e-04, -2.1587e-05),
    12: (0.0, 1.3216e-03, -3.0891e-05),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (93.5947, 0.8, (1.883, 40.8)),  # 1
        (7.3341, 2.0, None),
        (8.1581, 1.3, (1.946, 18)),
        (11.0345, d4, None),
        (INF, 0.0, None),  # 5: stop
        (5.3567, 1.6, (1.592, 67.1)),
        (-18.0652, 0.1, None),
        (5.7006, 1.5, (1.883, 40.8)),
        (-10.1432, 0.6, (1.9037, 31.3)),
        (3.1049, d10, None),  # 10
        (-247.6705, 1.9, (1.5327, 56.2)),
        (-9.746, d12, None),
        (INF, 0.3, (1.5444, 70.5)),
        (INF, 0.4, None),
        (INF, 0.5, (1.5163, 64.1)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7830616B2/example-6")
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

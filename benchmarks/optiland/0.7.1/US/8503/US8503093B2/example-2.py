"""US8503093B2/example-2: zoom lens, 6 elements, 3.91 to 18.43 mm, f/2.85 to 7.25. Optiland 0.7.1.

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
    1: (3.91, 2.85, 42.24, 11.785, 3.307, 1.512),
    2: (8.49, 4.24, None, 4.318, 7.786, 1.557),
    3: (18.43, 7.25, None, 0.879, 17.646, 1.657),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.9047, -7.31917e-04, -4.48631e-05, 4.7592e-06, -5.79203e-08),
    4: (2.286, -1.14753e-03, -8.71361e-06, 4.45605e-06, -8.73198e-08),
    6: (-4.6643, 9.48677e-04, -2.49585e-05, 0.0, 0.0),
    7: (-2.3464, 0.0, 0.0, 0.0, 0.0),
    12: (-2.517, 3.82584e-04, -4.56444e-05, 1.33199e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (300.1141, 0.6, (1.755, 52.34)),  # 1
        (4.6753, 1.1, None),
        (6.6199, 1.85, (1.6328, 23.35)),
        (13.2374, d4, None),
        (INF, -0.2, None),  # 5: stop
        (7.0117, 1.25, (1.59201, 67.05)),
        (-12.9927, 0.1, None),
        (3.5408, 1.3, (1.816, 46.63)),
        (14.2745, 0.4, (1.79504, 28.69)),
        (2.3832, d10, None),  # 10
        (1000.0, 1.9, (1.5311, 55.91)),
        (-6.9659, d12, None),
        (INF, 0.21, (1.5168, 63.88)),
        (INF, 0.3, None),
        (INF, 0.5, (1.5168, 63.88)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8503093B2/example-2")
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

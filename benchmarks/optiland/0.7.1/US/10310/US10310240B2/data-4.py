"""US10310240B2/data-4: zoom lens, 11 elements, 3.58 to 28.78 mm, f/1.65 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d17, d19
    1: (3.58, 1.65, 54.0, 0.6, 43.47, 1.61, 2.43),
    2: (12.94, 2.49, 18.1, 21.56, 10.89, 4.37, 11.27),
    3: (28.78, 4.0, 8.65, 11.61, 1.89, 7.39, 27.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.69717, 5.29542e-06, -8.48213e-09, 1.08032e-11, -1.94115e-15),
    2: (0.0, 5.40434e-06, -1.45891e-08, 2.47254e-11, -1.41142e-14),
    11: (-0.353765, -2.67039e-05, -8.76502e-08, -8.97303e-10, -9.98922e-12),
    12: (0.0, 2.30996e-05, -1.45948e-08, -2.45838e-09, 0.0),
    15: (-3.75337, -5.86132e-06, -5.87535e-09, 3.06371e-09, -3.20509e-11),
    18: (-35.5459, -3.74925e-05, -2.05436e-06, 7.41421e-10, 9.77184e-10),
    19: (0.0, 1.27535e-04, -1.23364e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (74.372, 4.3, (1.58313, 59.4)),  # 1
        (195.075, d2, None),
        (31.07, 1.3, (2.001, 29.1)),
        (12.816, 6.5, None),
        (55.837, 0.95, (1.83481, 42.7)),  # 5
        (17.607, 4.19, None),
        (-53.938, 0.8, (1.59522, 67.7)),
        (17.381, 2.73, (1.95906, 17.5)),
        (46.379, d9, None),
        (INF, 1.0, None),  # 10: stop
        (13.534, 3.6, (1.4971, 81.6)),
        (-75.582, 6.63, None),
        (18.37, 0.5, (2.00069, 25.5)),
        (10.623, 5.11, (1.4971, 81.6)),
        (-34.783, 0.15, None),  # 15
        (10.813, 2.54, (1.60311, 60.6)),
        (28.486, d17, None),
        (47.77, 0.5, (1.76802, 49.2)),
        (7.428, d19, None),
        (39.411, 2.12, (1.59522, 67.7)),  # 20
        (-16.844, 3.54, None),
        (INF, 1.99, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10310240B2/data-4")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

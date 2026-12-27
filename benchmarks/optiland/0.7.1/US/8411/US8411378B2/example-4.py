"""US8411378B2/example-4: zoom lens, 10 elements, 6.06 to 23.5 mm, f/1.85 to 3.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (6.06, 1.85, 39.355, 30.94, 4.79, 4.07),
    2: (8.49, 2.05, None, 18.6, 6.65, 5.1),
    3: (11.9, 2.37, None, 10.33, 10.54, 5.8),
    4: (16.68, 2.8, None, 4.06, 15.54, 7.48),
    5: (23.5, 3.69, None, 1.87, 28.87, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.739, 5.40475e-05, -4.01176e-08, -2.19141e-09, -1.10922e-11),
    8: (-0.988, 8.30299e-06, 8.04417e-07, 0.0, 0.0),
    9: (0.0, 2.97081e-05, 8.68368e-07, 0.0, 0.0),
    15: (0.0, 2.34582e-05, -6.75547e-07, 0.0, 0.0),
    18: (0.0, -1.60966e-04, 2.52705e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (24.314, 1.3, (1.58313, 59.38)),  # 1
        (12.15, 4.68, None),
        (-64.321, 1.2, (1.816, 46.62)),
        (13.543, 3.2, None),
        (22.75, 2.51, (2.00069, 25.46)),  # 5
        (111.688, d6, None),
        (INF, 0.34, None),  # 7: stop
        (16.371, 2.09, (1.7432, 49.34)),
        (-298.832, 0.1, None),
        (7.995, 2.66, (1.734, 51.47)),  # 10
        (15.184, 0.8, (1.76182, 26.52)),
        (5.954, 2.05, None),
        (-100.0, 0.7, (1.69895, 30.13)),
        (15.876, 2.48, (1.51633, 64.14)),
        (-15.347, d15, None),  # 15
        (18.758, 2.02, (1.48749, 70.23)),
        (-478.198, d17, None),
        (38.098, 1.5, (1.58313, 59.38)),
        (484.097, 1.01, None),
        (INF, 0.5, (1.54771, 62.84)),  # 20
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.51, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8411378B2/example-4")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

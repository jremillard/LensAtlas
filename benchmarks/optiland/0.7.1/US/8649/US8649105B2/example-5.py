"""US8649105B2/example-5: zoom lens, 12 elements, 5.13 to 5.87 mm, f/3.31 to 3.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d22, d24, d26
    1: (5.13, 3.31, 33.32, 0.6, 6.01, 14.35, 2.33, 6.15, 7.59),
    2: (11.92, 4.77, 18.01, 3.91, 3.51, 6.45, 10.24, 8.95, 4.79),
    3: (48.74, 5.74, 4.55, 14.73, 1.01, 0.18, 16.5, 8.7, 5.04),
    4: (36.08, 5.24, 6.13, 13.2, 1.26, 0.56, 16.13, 5.8, 7.95),
    5: (5.87, 3.56, 30.73, 0.85, 5.51, 12.93, 3.75, 7.0, 6.74),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.025613, -4.70562e-05, 0.0, 0.0),
    14: (-1.5662, 1.20103e-04, -1.26808e-06, 5.13438e-08),
    15: (20.0477, 4.31458e-05, 0.0, 0.0),
    19: (11.1736, -6.85687e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d22, d24, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (34.478, 1.0, (1.84666, 23.9)),  # 1
        (19.812, 4.0, (1.60311, 60.6)),
        (134.71, 0.1, None),
        (20.564, 2.5, (1.6968, 55.5)),
        (83.141, d5, None),  # 5
        (289.256, 0.8, (1.84954, 40.1)),
        (5.736, 3.8, None),
        (-11.857, 0.6, (1.883, 40.8)),
        (38.221, 0.1, None),
        (18.923, 1.8, (1.94595, 18)),  # 10
        (-33.26, d11, None),
        (INF, 8.3, (1.834, 37.2)),
        (INF, d13, None),
        (9.42, 2.3, (1.55332, 71.7)),
        (-49.606, 1.0, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (12.186, 0.7, (1.84666, 23.9)),
        (7.627, 0.7, None),
        (23.586, 2.0, (1.55332, 71.7)),
        (-7.223, 0.6, (1.7725, 49.6)),  # 20
        (-16.344, 0.35, None),
        (INF, d22, None),
        (-22.182, 0.7, (1.48749, 70.2)),
        (69.843, d24, None),
        (15.144, 2.6, (1.48749, 70.2)),  # 25
        (-28.336, d26, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8649105B2/example-5")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

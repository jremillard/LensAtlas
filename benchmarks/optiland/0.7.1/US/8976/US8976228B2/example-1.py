"""US8976228B2/example-1: zoom lens, 11 elements, 15.4 to 58.99 mm, f/2.88 to 5.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d21, d23
    1: (15.4, 2.88, 33.87, 1.1, 20.81, 0.5, 11.23, 5.41),
    2: (29.4, 4.58, 21.48, 4.57, 8.26, 2.79, 20.69, 4.99),
    3: (58.99, 5.94, 11.26, 18.67, 0.73, 0.81, 33.63, 5.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-8845.56, 8.00299e-06, -3.16834e-08, -5.90488e-11, 0.0),
    8: (0.232817, -3.41924e-06, 1.27878e-07, -1.02659e-09, 1.45962e-12),
    13: (-0.000285206, -2.69579e-05, -2.39976e-07, 5.1141e-09, -6.28897e-11),
    14: (-328.791, 8.60496e-06, -8.10877e-08, 7.39234e-10, 0.0),
    23: (-1.09602, -1.03709e-05, -4.05485e-08, 3.58272e-10, -7.4189e-13),
}  # fmt: skip


def rows(d6, d12, d20, d21, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (218.267, 1.7, (1.84666, 23.9)),  # 1
        (78.618, 0.34, None),
        (91.879, 2.4, (1.6968, 55.5)),
        (695.796, 0.15, None),
        (45.705, 2.8, (1.7725, 49.6)),  # 5
        (240.673, d6, None),
        (500.72, 1.3, (1.85135, 40.1)),
        (14.331, 5.29, None),
        (-74.641, 1.0, (1.7725, 49.6)),
        (54.944, 0.15, None),  # 10
        (22.877, 2.2, (1.92286, 18.9)),
        (66.178, d12, None),
        (14.293, 2.45, (1.84954, 40.1)),
        (195.351, 0.15, None),
        (11.741, 3.7, (1.7725, 49.6)),  # 15
        (-100.967, 0.5, (1.80518, 25.4)),
        (7.091, 1.4, None),
        (-177.768, 1.7, (1.48749, 70.2)),
        (-30.778, 1.0, None),
        (INF, d20, None),  # 20: stop
        (INF, d21, None),
        (428.83, 4.4, (1.6935, 53.2)),
        (-34.989, d23, None),
        (INF, 1.56, (1.51633, 64.1)),
        (INF, 1.78, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8976228B2/example-1")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

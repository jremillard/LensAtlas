"""US11009677B2/embodiment-2: zoom lens, 12 elements, 5.39 to 118.16 mm, f/1.65 to 3.71. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d22
    1: (5.39, 1.65, 36.57, 0.6, 31.67, 9.65, 3.57, 2.29),
    2: (43.23, 3.3, 5.29, 25.3, 6.97, 2.73, 7.03, 5.76),
    3: (118.16, 3.71, 1.94, 31.47, 0.8, 0.6, 2.07, 12.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.79983, 1.1585e-04, -3.23593e-07, 2.93014e-09, -2.76487e-11),
    19: (1.65429, -3.56963e-04, -2.79414e-06, -2.66105e-07, 0.0),
    20: (0.0, -3.96599e-04, -4.34069e-06, -1.59031e-07, -2.63324e-09),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (61.717, 1.5, (1.85478, 24.8)),  # 1
        (31.451, 6.89, (1.497, 81.5)),
        (1480.51, 0.15, None),
        (33.545, 3.97, (1.83481, 42.7)),
        (132.663, d5, None),  # 5
        (92.439, 0.9, (1.91082, 35.3)),
        (9.719, 4.33, None),
        (73.769, 0.7, (1.83481, 42.7)),
        (29.961, 2.13, None),
        (-31.016, 0.65, (1.7725, 49.6)),  # 10
        (36.763, 0.15, None),
        (23.025, 2.29, (1.95906, 17.5)),
        (-276.989, d13, None),
        (INF, d14, None),  # 14: stop
        (10.75, 4.6, (1.6935, 53.2)),  # 15
        (162.416, 4.16, None),
        (8.245, 0.6, (1.95906, 17.5)),
        (5.459, 3.74, None),
        (12.432, 3.42, (1.4971, 81.6)),
        (-15.114, d20, None),  # 20
        (-36.382, 0.5, (1.95375, 32.3)),
        (15.181, d22, None),
        (21.28, 2.12, (2.001, 29.1)),
        (-37.495, 2.56, None),
        (INF, 1.72, (1.51633, 64.1)),  # 25
        (INF, 2.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11009677B2/embodiment-2")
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

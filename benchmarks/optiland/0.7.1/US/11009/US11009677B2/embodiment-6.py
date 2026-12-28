"""US11009677B2/embodiment-6: zoom lens, 12 elements, 5.82 to 92.67 mm, f/1.65 to 3.71. Optiland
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
    1: (5.82, 1.65, 34.51, 0.6, 30.03, 7.05, 3.2, 2.37),
    2: (37.58, 3.3, 6.08, 23.98, 6.65, 2.49, 6.92, 3.21),
    3: (92.67, 3.71, 2.47, 29.83, 0.8, 0.6, 2.87, 9.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.96028, 1.12763e-04, -4.29822e-07, 2.31898e-09, -2.16112e-11),
    19: (2.0409, -4.06858e-04, -3.07141e-06, -2.94341e-07, 0.0),
    20: (0.0, -4.64468e-04, -5.34166e-06, -1.30014e-07, -4.26132e-09),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (65.554, 1.5, (1.85478, 24.8)),  # 1
        (31.892, 6.24, (1.497, 81.5)),
        (-1430.851, 0.15, None),
        (32.623, 4.08, (1.83481, 42.7)),
        (125.937, d5, None),  # 5
        (93.123, 0.9, (1.91082, 35.3)),
        (9.582, 4.25, None),
        (161.981, 0.7, (1.83481, 42.7)),
        (40.045, 2.02, None),
        (-25.529, 0.65, (1.7725, 49.6)),  # 10
        (54.54, 0.15, None),
        (26.867, 2.14, (1.95906, 17.5)),
        (-115.524, d13, None),
        (INF, d14, None),  # 14: stop
        (10.995, 4.65, (1.6935, 53.2)),  # 15
        (-664.633, 4.23, None),
        (8.362, 0.6, (1.95906, 17.5)),
        (5.39, 3.47, None),
        (12.333, 3.3, (1.4971, 81.6)),
        (-15.714, d20, None),  # 20
        (-62.746, 0.5, (1.95375, 32.3)),
        (13.837, d22, None),
        (20.647, 1.89, (2.001, 29.1)),
        (-43.59, 3.08, None),
        (INF, 1.72, (1.51633, 64.1)),  # 25
        (INF, 2.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11009677B2/embodiment-6")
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
